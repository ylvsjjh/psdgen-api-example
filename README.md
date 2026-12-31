# PSDGen 批量套图 · Codex 插件、SKU 核对与 Node.js 示例

[PSDGen](https://www.psdgen.com/)（psdgen.com）是一款电商商品图工具，支持 PSD 批量套图和按张收费的 AI 生图。仓库提供免费本地检查工具和独立的在线出图示例。

## 电商批量套图后，怎么按 SKU 分文件夹下载？

用自己的 PSD 样机批量替换图片智能对象，生成完成后点「下载整套」，一个货号一个文件夹。以下三份中文练习可直接下载核对，无需下单。

| 遇到的问题 | 可以自己核对的材料 |
| --- | --- |
| [用自己的 PSD 批量替换智能对象，怎么找对图层？](sku/psd-layer-check/) | 同一张灯塔印花的正面和近景成品，选错背景与选对画芯的对照，附 6 款导入表和 12 张成品明细 |
| [100 款印花生成 300 张商品图，怎么检查跨批漏图和错款？](sku/sku-folders/) | 真实 ZIP 中的两款、6 张 JPG、完整 300 行核对表和目录截图。另附[自有 PSD 上传及图层识别实录](https://www.psdgen.com/guides/psd-smart-objects?lang=zh#own-run) |
| [同款多色怎么填 CSV，避免深色和浅色商品串图？](sku/denim/) | 对比一款一图和按角度分图的填法，附正确清单、错配练习表和 6 行对照结果 |

## 用 Codex 检查 PSD，按 SKU 验收商品图

[PSDGen 商品图助手](plugins/psdgen-mockups/)可以找出 PSD 中的图片智能对象，生成按款导入 CSV，检查 ZIP 是否漏图。给出可信的原始摘要后，还能定位文件名没变、内容却被换过的图。脚本只用 Python 3.9 或更高版本的标准库，无需 PSDGen 密钥。

**卖家试用** · [两包各 12 张图，怎样查出哪款放错了？](https://github.com/ylvsjjh/psdgen-api-example/releases/tag/v1.0.3) 用公开画框 PSD 和模拟错位的交付包体验两项技能，欢迎反馈卡住的地方。无需提供店铺数据。

### 按需安装一个技能

在你打算处理商品图的项目目录执行。使用 Skills CLI 1.13.1 时，准备 Node.js 22.20 或更高版本、Git 和 Python 3.9 或更高版本。已有完整插件的用户可以直接使用两个技能，跳过重复安装。

| 当前任务 | 单独安装到 Codex 项目 |
| --- | --- |
| [预检 PSD 智能对象，生成导入 CSV](plugins/psdgen-mockups/skills/psd-mockup-prep/SKILL.md) | `npx skills add ylvsjjh/psdgen-api-example --skill psd-mockup-prep -a codex` |
| [核对 SKU 目录，检查 ZIP 漏图和错款](plugins/psdgen-mockups/skills/sku-mockup-check/SKILL.md) | `npx skills add ylvsjjh/psdgen-api-example --skill sku-mockup-check -a codex` |

在当前项目中新开 Codex 会话。下载[画框成品 ZIP](https://www.psdgen.com/downloads/own-results.zip)和[原始核对表](https://www.psdgen.com/downloads/own-verified.csv)，放入同一目录后试试这句。

> 用 $sku-mockup-check 核对 own-results.zip 和 own-verified.csv。按款号列出缺失、重复和内容不符的图片。不要解压或修改原件。

原包有 6 个 SKU，共 12 张 JPG，12 张摘要都应相符。自己的成品只有路径清单时，能核对数量和文件名，无法据此确认图案正确。

[Skills CLI](https://www.skills.sh/docs/cli) 默认有匿名安装统计，安装前可设置 `DISABLE_TELEMETRY=1` 退出。两个技能的 Python 脚本只处理本地文件。Codex 自身的数据处理设置仍适用。

### 在技能目录中查看

| 目录 | 套图前检查模板 | 交付后核对图片 |
| --- | --- | --- |
| [skills.sh](https://www.skills.sh/ylvsjjh/psdgen-api-example) | [PSD 智能对象](https://www.skills.sh/ylvsjjh/psdgen-api-example/psd-mockup-prep) | [SKU 交付验收](https://www.skills.sh/ylvsjjh/psdgen-api-example/sku-mockup-check) |
| AgentSkill.sh | [模板和脚本](https://agentskill.sh/@ylvsjjh/psd-mockup-prep) | [核对脚本](https://agentskill.sh/@ylvsjjh/sku-mockup-check) |
| Agent-Skills.md | [预检说明](https://agent-skills.md/skills/ylvsjjh/psdgen-api-example/psd-mockup-prep) | [核对说明](https://agent-skills.md/skills/ylvsjjh/psdgen-api-example/sku-mockup-check) |

目录中的版本可能滞后。检查外来模板时，请使用最新脚本。预检报告按输入顺序标记模板，隐藏不合规或过长的图层名。真实图位仍保留在本机交付清单中。

### 一次安装完整的 Codex 插件

```sh
codex plugin marketplace add https://github.com/ylvsjjh/psdgen-api-example.git
codex plugin add psdgen-mockups@psdgen-tools
```

[中文安装指南和演示](https://www.psdgen.com/guides/codex-psd-mockups?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=codex_plugin) · [6 款画框的 12 张成品](https://www.psdgen.com/guides/psd-smart-objects?lang=zh&utm_source=github#own-run) · [100 款 T 恤的 300 张成品](https://www.psdgen.com/examples/t-shirt-print?lang=zh&utm_source=github#run-300) · [两张图互换后的核对结果](codex/check-results.json)

## 用 Node.js 替换 PSD 智能对象

用一张商品图替换模板里的 `sucai1`，先看单张报价，确认后出一张样图。这个示例由 PSDGen 团队提供，只用 Node.js 22 及以上版本的内置模块。

**只想按 SKU 整理商品图？** [免费离线清单工具与 100 款示例](sku/)可以生成导入 CSV，检查 300 个预期图位有没有缺图、重图或多图。下载后在浏览器打开即可。另见[两款印花的六张成品](https://www.psdgen.com/examples/t-shirt-print?lang=zh&utm_source=github#outputs)和[按 SKU 打包教程](https://www.psdgen.com/guides/batch-sku-export?lang=zh&utm_source=github)。

**PSDGen 批量套图多少钱？**　[PSDGen 官网](https://www.psdgen.com/) · [官方价格表](https://www.psdgen.com/pricing)

PSDGen 按成功交付的张数计费。模板画布长边不超过 1600 px 的小图每张 0.02 元，超过 1600 px 的大图每张 0.10 元。

100 款印花，每款 2 个小图位、1 个大图位，300 张全部交付共 **14 元**（200 × 0.02 元 + 100 × 0.10 元）。单次最多 200 张，每月最多生成 500 张。余额、存储和当月剩余额度充足时，网页只需确认一次，自动按整款分两批处理。14 元是本例费用，充值最低档为 20 元。实际费用以提交前的报价为准。[查看 100 款算例](https://www.psdgen.com/pricing?lang=zh#batch-title)（2026 年 12 月 23 日核对）。

**提交超时了？** 用原来的报价编号和点数重试 `submit`。已有任务会返回原来的 `job_id`。重新执行 `quote` 会创建新项目和新报价。

[完整 API 文档](https://www.psdgen.com/developers/api?utm_source=github) · [智能对象教程](https://www.psdgen.com/guides/psd-smart-objects?utm_source=github) · [OpenAPI](https://www.psdgen.com/openapi.json)

[下载 Postman 只读集合](https://raw.githubusercontent.com/ylvsjjh/psdgen-api-example/main/PSDGen-readonly.postman_collection.json) · [使用步骤](#postman)

## API 密钥可以直接用在 MCP 上吗？

`psk_` 开头的密钥只用于 `https://www.psdgen.com/v1` 下的开放 API。本示例和 Postman 都可以用它发请求，无需在请求中填写账号密码。

如果要让 AI 助手操作，请在支持远程 MCP 和 OAuth 的客户端添加 `https://www.psdgen.com/mcp`，按提示登录 PSDGen 并授权。给 MCP 手填 API 密钥会返回 401。移除手动设置的请求头后重新连接，详见 [MCP 授权说明](https://www.psdgen.com/developers/mcp?utm_source=github#auth)。

## 1. 检查权限

在 [PSDGen 控制台](https://www.psdgen.com/app#developer)的「开发者」页面创建 API 密钥，用于 `/v1`。把密钥保存在服务端环境变量 `PSDGEN_API_KEY` 里。不要把它写入脚本、前端、截图或 Issue。

下面的命令适用于 Bash 和 zsh。执行第二段时，粘贴密钥并回车，终端会隐藏输入。

```sh
git clone https://github.com/ylvsjjh/psdgen-api-example.git
cd psdgen-api-example
node --version
```

```sh
read -rs PSDGEN_API_KEY && export PSDGEN_API_KEY && node run.mjs check
```

`check` 只查询环境、可用操作和权限。省略命令也只会查询。要跑完整示例，返回的操作里应包含 `render`。由于示例会创建新项目，请使用可访问全部项目且有以下权限的密钥。

- `projects:write`、`assets:write`、`templates:write`
- `jobs:write`、`jobs:read`

<a id="postman"></a>

### 在 Postman 里先试一条只读请求

1. 在 Postman 中点击 **Import**，选择本仓库的 [PSDGen-readonly.postman_collection.json](PSDGen-readonly.postman_collection.json)。集合里只有一条 GET 请求，不会新建项目、上传文件或提交出图。
2. 在当前环境添加变量 `PSDGEN_API_KEY`，仅设置本地值并标为敏感。只填密钥本身，保留集合预设的 Bearer Token，避免重复添加前缀。不要将真实密钥提交到仓库。
3. 确认目标为 `https://www.psdgen.com/v1/account/limits`，点击 **Send**。响应 200 表示凭据有效。继续检查 `available_operations` 是否包含 `render`，并对照上面的 `key.scopes`。限定项目的密钥也能查询权限。后面的 Node.js 示例会新建项目，需要 `key.project_ids` 为 `null`。

要查看其他请求，可导入[完整 OpenAPI](https://www.psdgen.com/openapi.json) 或复制[官网的 cURL 示例](https://www.psdgen.com/developers/api?utm_source=github#verify)。

## 2. 先拿一份报价

```sh
node run.mjs quote
```

脚本会下载并校验官网的[商品图](https://www.psdgen.com/downloads/product.png)和[模板](https://www.psdgen.com/downloads/template.psd)，在你的账户中新建项目，上传两份文件，等模板解析完成再报价。**这一步会在账户中保存项目与素材，不提交出图任务。**

想用自己的文件时，在当前目录放好 `product.png` 和 `template.psd`，将上面的命令换成 `node run.mjs quote --local`。只有这个选项会上传本机文件。模板应只有一个图片智能对象，且没有其他必填图层。

核对终端输出的环境、项目名称、图层、最高点数 `max_points`、最高金额 `max_price` 和有效期 `expires_at`。记下 `quote_id`。只想了解价格可以停在这里。

## 3. 确认后提交一张，再下载

**在正式环境执行 submit 会提交真实任务，成功交付会扣费。** 只使用上一步自己确认过的单张报价。把下方的 `QUOTE_ID` 和 `POINTS` 分别换成实际报价编号和完整的整数点数，点数以本次报价为准。

```sh
node run.mjs submit QUOTE_ID POINTS
```

拿到 `job_id` 后，用它替换下方的 `JOB_ID`。

```sh
node run.mjs result JOB_ID
```

脚本按响应中的 `Retry-After` 轮询，最多查询 20 次。仍在处理就用同一编号再查。结果保存为 `result-任务编号.png`、`.jpg` 或 `.webp`，已有文件会保留。取件地址临时有效，不要分享。用完可以执行 `unset PSDGEN_API_KEY`。

## 请求超时怎样避免重复下单？

`quote` 读取模板的 `slots`，用图片智能对象的实际名称绑定商品图。这里的 `slot` 表示商品图位，`sucai1` 是 PSD 内的图层名。

```json
{
  "slot": "主图",
  "bindings": { "sucai1": { "asset_id": "<商品图编号>" } }
}
```

`submit` 先查询原报价。已关联任务时直接返回任务编号。否则校验点数和有效期，再向 `POST /v1/jobs` 发出固定内容的请求。

```js
const body = JSON.stringify({ quote_id: id, max_points: q.max_points });
const idempotencyKey = 'sample-' + id;
```

用官网演示文件和本地模拟渲染服务测试同一份报价，首次提交后分别重试，观察到以下结果。

| 重试方式 | HTTP | 结果 |
| --- | --- | --- |
| 相同幂等键、相同请求体 | 202 | 返回原任务，响应头含 `Idempotency-Replayed: true` |
| 相同幂等键，仅调整 JSON 缩进 | 409 | `idempotency_conflict` |
| 更换幂等键，沿用原报价编号 | 200 | 返回该报价关联的原任务 |

这轮本地测试最终只有一个模拟任务。自己接入时建议保存报价编号、幂等键和原始请求体，收到回执后保存任务编号。遇到 409 先核对内容和原任务，避免直接重新报价。

## 常见问题

- **401 · `invalid_key`**　检查请求地址是否包含 `/v1/`、密钥是否过期或已吊销，以及请求头里是否重复写了 `Bearer`。修正后先运行 `node run.mjs check`。
- **403 · `insufficient_scope`**　可以在 Postman 响应中查看 `error.details.required_scope`，再对照 `node run.mjs check` 输出的权限列表。若是其他错误码，按响应中的 `error.code` 查[常见错误](https://www.psdgen.com/developers/api?utm_source=github#errors)。
- **报价已过期**　先确认原报价没有提交成功，再决定是否重新报价。
- **只换了一张图，如何批量出图？**　这个示例只提交一张样图。批量生产前还要验收样张、发布模板，详见[模板发布与批量流程](https://www.psdgen.com/developers/api?utm_source=github#publish)。

## 两项技能的许可范围

自 1.0.3 起，仅 [PSD 预检](plugins/psdgen-mockups/skills/psd-mockup-prep/LICENSE) 与 [SKU 核对](plugins/psdgen-mockups/skills/sku-mockup-check/LICENSE) 两个目录各自的 `SKILL.md` 和 `scripts/*.py` 采用 MIT 许可。请保留版权及许可声明。此许可不涵盖其他代码、界面配置、商标、图标、样例素材或在线服务。
