# PSDGen 商品图助手

准备给 6 幅画做正面和近景，导入表写几行？每款两个视角用同一张印花时，只用写 6 行。交付时应当拿到 6 个款号文件夹，每个文件夹 2 张图。

这套免费的 Codex 插件把批量套图前后的两件事分开处理。可以单独使用其中一个技能。

| 要处理的问题 | 使用的技能 | 得到什么 |
| --- | --- | --- |
| 模板中哪一层能换图？哪些名称重复？ | [psd-mockup-prep](skills/psd-mockup-prep/) | 图片智能对象候选、重名和命名提示 |
| 每个 SKU 用哪张印花，要交付哪些视角？ | 同上 | 导入表 import.csv 和预期路径 expected.csv |
| ZIP 里漏了哪张？有没有两个款号放反了？ | [sku-mockup-check](skills/sku-mockup-check/) | 路径差异，有可信核对表时再检查内容和疑似错位 |

脚本在本机运行，不上传文件、不用 PSDGen 密钥，不合成图片或下单。Codex 自身的账号、使用额度和数据处理设置仍适用。请先用公开素材练习。

**卖家试用** · [两包各 12 张图，怎样查出哪款放错了？](https://github.com/ylvsjjh/psdgen-api-example/releases/tag/v1.0.3) 用公开画框 PSD 和模拟错位的交付包体验两项技能，欢迎反馈卡住的地方。无需提供店铺数据。

## 安装

可以[按需安装单个技能](../../README.md#按需安装一个技能)，或者按下面的步骤安装完整插件。选择一种安装方式即可。

需要支持 `codex plugin` 的 Codex CLI、Git 和 Python 3.9 或更高版本。查看源码后，在终端添加本仓库并安装。

```sh
codex plugin marketplace add https://github.com/ylvsjjh/psdgen-api-example.git
codex plugin add psdgen-mockups@psdgen-tools
codex plugin list --marketplace psdgen-tools
```

在练习目录里开启新的 Codex 会话。可直接复制下方提示，也可从技能菜单选择。安装源为本仓库，插件由 PSDGen 团队维护。[图文安装指南](https://www.psdgen.com/guides/codex-psd-mockups?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=codex_plugin)

### 1. 检查自有 PSD 并制作导入清单

下载并解压[画框示例素材](https://www.psdgen.com/downloads/own-inputs.zip)，含两份 PSD、6 张 PNG 和原始 CSV。在解压后的文件夹里使用以下提示。

> 用 $psd-mockup-prep 检查两份画框 PSD，列出图片智能对象。按画框6款.csv 里的款号和文件名，为每个 SKU 的正面和近景准备同一张图。把导入表和预期清单写进新目录，和原表逐行比较。不要上传文件或下单。

从 1.0.2 起，预检用序号对应模板，保留不超过 64 个字符的合规图层标识。超长或不合规的名称只显示编号。制作清单时，命令行回报图位数，具体图位名保留在本地 expected.csv 中。

两份模板应当各有一个 `Artwork`。每款的 `slot` 留空，让这张图同时匹配两个模板的同名图层。预计 6 行导入、12 行交付。也可从与印花同目录的两列 UTF-8 文件开始。

```csv
sku,filename
ART-066,印花-066.png
ART-067,印花-067.png
```

按模板文件名去掉 .psd 作为图位名。每批 1–100 款、1–20 个图位。脚本仅检查标准 8 位 PSD 主文档的图层标记和命名。模板要用同名、唯一的图片智能对象，各视角使用同一张印花。印花只核对文件名和非空状态。正式制作前请用一款试样。[查看画框实录](https://www.psdgen.com/guides/psd-smart-objects?lang=zh&utm_source=github#own-run)

### 2. 验收成品 ZIP

下载[12 张画框图](https://www.psdgen.com/downloads/own-results.zip)和[原始核对表](https://www.psdgen.com/downloads/own-verified.csv)，ZIP 保持原样。

> 用 $sku-mockup-check 对照 own-verified.csv 核对 own-results.zip，按 SKU 列出缺图、重复、摘要不一致和疑似错位。只读，不要移动文件。

也可以换成 [300 张 T 恤图](https://www.psdgen.com/downloads/tee-300-results.zip)和[对应的核对表](https://www.psdgen.com/downloads/tee-300-verified.csv)。[查看生成和分批实录](https://www.psdgen.com/examples/t-shirt-print?lang=zh&utm_source=github#run-300)

| PSDGen 团队实测，2026 年 12 月 31 日 | 路径覆盖 | SHA-256 相同 | 疑似错位 |
| --- | ---: | ---: | ---: |
| 画框原包 | 12/12 | 12/12 | 0 |
| 在副本中互换 ART-066 与 ART-067 的近景，保留文件名 | 12/12 | 10/12 | 2 |
| T 恤原包 | 300/300 | 300/300 | 0 |

[逐项结果和错位路径](../../codex/check-results.json) · [300 条预期路径](../../sku/expected-300.csv)

只有 `expected.csv` 时，能够发现漏图、重图、多图和空文件。核对内容还需要独立、可信的原始摘要。直接用待查 ZIP 制表无法发现包里已有的错误。摘要不同也可能来自重新压缩，实际印花和裁切请人工复核。

### 3. 用 Python 直接复核

也可以下载仓库，用 Python 运行相同的脚本。以下命令从本 README 所在的目录执行。将素材解压到新建的 `sample` 下，核对表和成品 ZIP 也放在该目录中。

```sh
python3 -B skills/psd-mockup-prep/scripts/inspect_psd.py sample/画框正面.psd sample/画框近景.psd
python3 -B skills/psd-mockup-prep/scripts/prepare.py --items sample/画框6款.csv --layer Artwork --out sample/plan sample/画框正面.psd sample/画框近景.psd
python3 -B skills/sku-mockup-check/scripts/check.py sample/plan/expected.csv sample/own-results.zip
python3 -B skills/sku-mockup-check/scripts/check.py sample/own-verified.csv sample/own-results.zip --details
```

`sample/plan` 必须尚不存在。成品可以是 ZIP 或目录，最上层应为各款号文件夹。若统一多一层目录，可用 `--prefix 目录名` 限定核对范围。返回 0 表示本次检查通过，1 表示没有合规图片候选或发现交付差异，2 表示无法完成。从仓库根目录运行 `python3 -B -m unittest discover -s tests` 可执行本地测试。

## 两项技能的许可范围

自 1.0.3 起，仅 [PSD 预检](skills/psd-mockup-prep/LICENSE) 与 [SKU 核对](skills/sku-mockup-check/LICENSE) 两个目录各自的 `SKILL.md` 和 `scripts/*.py` 采用 MIT 许可。请保留版权及许可声明。此许可不涵盖其他代码、界面配置、商标、图标、样例素材或在线服务。
