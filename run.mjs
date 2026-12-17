import { createHash } from 'node:crypto';
import { readFile, writeFile } from 'node:fs/promises';
import { setTimeout as wait } from 'node:timers/promises';

const api = 'https://www.psdgen.com/v1';
const key = process.env.PSDGEN_API_KEY;
const [command = 'check', ...args] = process.argv.slice(2);
const isId = value => /^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/.test(value);
const sha256 = data => createHash('sha256').update(data).digest('hex');
const sample = {
  'product.png': 'b5981316debbe042ddd0f2306c5cab218ca78b38ca97a654bb8e283a37b5fc1e',
  'template.psd': '654a3045e9a43bfbbbc66e3d83d1c892e0bcfd66c7988ded2b4ea3375475a402'
};

class ExampleError extends Error {}
function ensure(ok, message) {
  if (!ok) throw new ExampleError(message);
}

// 仅向固定地址发送密钥。示例素材和结果文件均不携带认证头。
async function request(path, input, idempotencyKey) {
  const headers = { Authorization: 'Bearer ' + key };
  if (idempotencyKey) headers['Idempotency-Key'] = idempotencyKey;
  let body = input;
  if (input && !(input instanceof FormData)) {
    headers['Content-Type'] = 'application/json';
    body = JSON.stringify(input);
  }
  const response = await fetch(api + path, {
    method: input ? 'POST' : 'GET', headers, body,
    redirect: 'error', signal: AbortSignal.timeout(60000)
  });
  const data = await response.json().catch(() => null);
  if (!response.ok || !data) {
    const info = [data?.error?.code, response.headers.get('X-Request-Id')]
      .filter(s => typeof s === 'string' && /^[\w-]{1,96}$/.test(s));
    throw new ExampleError(['HTTP', response.status, ...info].join(' '));
  }
  const seconds = Number(response.headers.get('Retry-After'));
  return { ...data, waitMs: seconds > 0 ? seconds * 1000 : 3000 };
}

async function download(url) {
  const response = await fetch(url, { redirect: 'error', signal: AbortSignal.timeout(60000) });
  ensure(response.ok, '文件下载失败，HTTP ' + response.status);
  return new Uint8Array(await response.arrayBuffer());
}

async function loadFile(name, local) {
  if (local) return readFile(name);
  const bytes = await download('https://www.psdgen.com/downloads/' + name);
  ensure(sha256(bytes) === sample[name], '官网示例文件有变化，请检查新版示例。');
  return bytes;
}

function checkScopes(limits, scopes) {
  const missing = scopes.filter(s => !limits.key.scopes.includes(s));
  ensure(!missing.length, '密钥缺少权限 ' + missing.join(', '));
}

async function quote(local) {
  const limits = await request('/account/limits');
  checkScopes(limits, ['projects:write', 'assets:write', 'templates:write', 'jobs:write', 'jobs:read']);
  ensure(limits.key.project_ids === null, '本示例会新建项目，需要可访问全部项目的密钥。');
  ensure(limits.available_operations.includes('render'), '当前账户未开放套图能力。');
  const image = await loadFile('product.png', local);
  const psd = await loadFile('template.psd', local);
  const { id: project_id } = await request('/projects', { name: '商品图试样 ' + new Date().toISOString() });
  async function upload(name, role, bytes) {
    const form = new FormData();
    form.set('project_id', project_id);
    form.set('role', role);
    form.set('file', new Blob([bytes]), name);
    return (await request('/assets', form)).asset_id;
  }
  const asset_id = await upload('product.png', 'product_image', image);
  const source_asset_id = await upload('template.psd', 'source_psd', psd);
  let t = await request('/templates', { project_id, source_asset_id, name: '单图示例' });
  const version = t.version_id;
  for (let i = 0; i < 20 && t.status === 'parsing'; i++) {
    await wait(t.waitMs);
    t = await request('/templates/' + version);
  }
  ensure(t.status === 'parsed', '请在控制台检查模板解析状态。');
  const targets = t.slots.filter(s => s.type === 'image');
  ensure(targets.length === 1 && !t.slots.some(s => s.required && s.type !== 'image'),
    '本示例需要单个图片智能对象，其他必填图层请参照 API 文档逐一绑定。');
  const layer = targets[0].key;
  const cell = {
    cell_id: 'sku-main', sku: '示例款', slot: '主图',
    template_version_id: version, bindings: { [layer]: { asset_id } }
  };
  const q = await request('/quotes', {
    project_id, operation: 'render', inputs: { purpose: 'sample', cells: [cell] }
  });
  console.log({ env: limits.env, project: q.project_name, layer, quote_id: q.quote_id,
    max_points: q.max_points, max_price: q.max_price, expires_at: q.expires_at });
  console.log('已报价，尚未提交。确认后才运行 submit。');
}

async function submit(id, points) {
  ensure(isId(id) && /^(0|[1-9]\d{0,7})$/.test(points), '请提供报价 ID 和确认点数。');
  const limits = await request('/account/limits');
  checkScopes(limits, ['jobs:read', 'jobs:write']);
  const q = await request('/quotes/' + id);
  ensure(q.quote_id === id && q.max_points === Number(points) && q.operation === 'render'
    && q.cells === 1, '请核对单张套图的报价编号和点数。');
  if (q.run_id) return console.log({ job_id: q.run_id, existing: true });
  ensure(Date.parse(q.expires_at) > Date.now(), '报价已过期，请核实任务后重新报价。');
  // 同一报价固定请求体和幂等键，网络超时后可原样重试。
  const job = await request('/jobs', { quote_id: id, max_points: q.max_points }, 'sample-' + id);
  console.log({ job_id: job.job_id, status: job.status });
}

async function result(id) {
  ensure(isId(id), '请提供有效的任务 ID。');
  for (let i = 0; i < 20; i++) {
    const j = await request('/jobs/' + id);
    if (['queued', 'running', 'reconciling'].includes(j.status)) {
      await wait(j.waitMs);
      continue;
    }
    ensure(j.status === 'succeeded' && j.downloads?.length === 1, '请在控制台检查任务状态和成品数量。');
    const file = j.downloads[0];
    const ext = new Map([['image/png', 'png'], ['image/jpeg', 'jpg'], ['image/webp', 'webp']]).get(file.mime);
    ensure(ext && file.url.startsWith(api + '/files/'), '请检查文件类型和下载地址。');
    const bytes = await download(file.url);
    ensure(bytes.length === file.bytes, '文件大小不符，请重新取件。');
    const name = 'result-' + id + '.' + ext;
    await writeFile(name, bytes, { flag: 'wx', mode: 0o600 });
    return console.log({ name, bytes: bytes.length, charged: j.billing.charged_points });
  }
  throw new ExampleError('仍在处理，请稍后用同一任务 ID 再查询。');
}

try {
  const usage = '用法 node run.mjs check | quote [--local] | submit QUOTE_ID POINTS | result JOB_ID';
  if (command === '--help') {
    console.log(usage);
  } else {
    ensure(key && /^[\x21-\x7e]+$/.test(key), '请检查环境变量 PSDGEN_API_KEY，注意空格和换行。');
    if (command === 'check' && !args.length) {
      const limits = await request('/account/limits');
      console.log({ env: limits.env, operations: limits.available_operations, scopes: limits.key.scopes });
    } else if (command === 'quote' && (!args.length || (args.length === 1 && args[0] === '--local'))) {
      await quote(args[0] === '--local');
    } else if (command === 'submit' && args.length === 2) await submit(...args);
    else if (command === 'result' && args.length === 1) await result(args[0]);
    else throw new ExampleError(usage);
  }
} catch (error) {
  // 底层异常可能含请求头或临时下载链接，不直接输出。
  const message = error instanceof ExampleError ? error.message
    : error.code === 'EEXIST' ? '结果已存在，未覆盖。'
    : error.code === 'ENOENT' ? '请检查当前目录的 product.png 和 template.psd。'
    : '请求或读写文件失败。提交中断时请用原报价和原点数重试。';
  console.error(key ? message.replaceAll(key, '[已隐藏]') : message);
  process.exitCode = 1;
}
