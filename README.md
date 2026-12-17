# PSDGen API · 用 Node.js 替换 PSD 智能对象

用一张商品图替换模板里的 `sucai1`，先看单张报价，确认后出一张样图。这个示例由 PSDGen 团队提供，只用 Node.js 22 及以上版本的内置模块。

**提交超时了？** 用原来的报价编号和点数重试 `submit`。已有任务会返回原来的 `job_id`。重新执行 `quote` 会创建新项目和新报价。

[完整 API 文档](https://www.psdgen.com/developers/api) · [智能对象教程](https://www.psdgen.com/guides/psd-smart-objects) · [OpenAPI](https://www.psdgen.com/openapi.json)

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

- **401 或 403**　检查 API 密钥、项目范围、账户可用状态和权限。用 `check` 核实当前环境。
- **报价已过期**　先确认原报价没有提交成功，再决定是否重新报价。
- **只换了一张图，如何批量出图？**　这个示例只提交一张样图。批量生产前还要验收样张、发布模板，详见[模板发布与批量流程](https://www.psdgen.com/developers/api#publish)。
