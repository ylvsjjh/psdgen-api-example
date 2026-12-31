# 电商批量套图，自己的 PSD 里该替换哪一层？

有两份画框样机，一份正面、一份近景。每换一张印花都要出两张商品图。最容易填错的地方是导入表里的 `layer`。这次我们要换的是画芯，所以填 `Artwork`，让画框背景 `Frame` 保持原样。

**已有带图片智能对象的 PSD，可以在浏览器里用 PSDGen 批量换图，无需在电脑上安装 Photoshop。** 上传模板，核对识别出的图层，再导入每个 SKU 对应的图片。生成完成后，点「下载整套」，ZIP 里每个货号一个文件夹。适合要交 JPG 或 PNG 商品图的团队。需要继续编辑分层文件时，请保留源 PSD。

[看 48 秒上传与替换实录](https://www.psdgen.com/guides/psd-smart-objects?lang=zh#own-film) · [下载含两份 PSD 和成品的公开练习包](https://github.com/ylvsjjh/psdgen-api-example/releases/download/v1.0.3/PSDGen-Codex-trial.zip) · [看 12 张成品如何对应到模板](verified.csv)

## 先看同一个货号的两张图

把灯塔下方的数字 **066** 当作核对点。先看正面图和近景图是否都保留了这个数字，再看画芯四周有没有裁掉图案。

| 原印花 | 正面商品图 | 近景商品图 |
|:---:|:---:|:---:|
| ![ART-066 灯塔原印花](source.png) | ![ART-066 正面成品](front.jpg) | ![ART-066 近景成品](detail.jpg) |
| 印花-066.png | 画框正面.jpg | 画框近景.jpg |

三张图片取自练习包。右边两张来自 `delivery-A.zip` 的 `ART-066` 文件夹，保留了原始图片数据。下载素材和本地核对免费，重新在工作台生成正式成品需登录并按报价付费。

## 同样的 6 款印花，换一个图层名会怎样？

PSDGen 团队于 2026 年 12 月 31 日用两份自制模板复核。先在本机读取图层，再对比两种清单写法。[查看图层检查原始结果](layers.json)。

| PSD 模板 | 画布 | 图片智能对象 | 普通图层数 |
| --- | --- | --- | ---: |
| 画框正面.psd | 1200 × 1290 | Artwork | 1 |
| 画框近景.psd | 1200 × 1200 | Artwork | 1 |

- **用 Frame**。把背景名传给本地清单工具，工具在第一份模板就停止，没有写出导入表。这个错误在出图前就能发现。
- **用 Artwork**。两份模板各找到一个同名的图片智能对象，得到 [6 行导入数据](import.csv)，预计生成 12 张。再将实际交付的原包和[官网核对表](https://www.psdgen.com/downloads/own-verified.csv)逐项比对，12 个路径、文件大小和 SHA-256 摘要全部相符。

这两次对照只在本机生成清单。正式成品来自[单独录制的官网操作](https://www.psdgen.com/guides/psd-smart-objects?lang=zh#own-run)。`Artwork` 只适用于这组模板，使用自己的 PSD 时应抄录实际图层名。

## 一行 CSV 为什么能填两份模板？

```csv
sku,slot,layer,filename
ART-066,,Artwork,印花-066.png
```

两个逗号中间的 `slot` 留空。因为两个视角共用一张画芯、图层又同名，这一行同时适用于正面和近景。下载后检查下列路径。

```text
ART-066/
├── 画框正面.jpg
└── 画框近景.jpg
```

如果不同视角使用不同图片，请改用[按图位分别指定文件的写法](../denim/)。若模板只有合并后的背景，先请设计师保留可替换的图片智能对象，详见[图层识别排查](https://www.psdgen.com/help/psd-layer-not-replaced?lang=zh#not-detected)。

## 不上传自己的素材，怎样复查？

先解压公开练习包，保留两个内层 ZIP 不解压。可直接对照本页的图层表和成品，也可以用 Python 3.9 或更高版本在本机核对。将仓库里的 [inspect_psd.py](../../plugins/psdgen-mockups/skills/psd-mockup-prep/scripts/inspect_psd.py) 和 [prepare.py](../../plugins/psdgen-mockups/skills/psd-mockup-prep/scripts/prepare.py) 保存在解压后放有两份 PSD 的目录，打开终端进入该目录。

```sh
python3 -B inspect_psd.py -- "画框正面.psd" "画框近景.psd"
python3 -B prepare.py --items "画框6款.csv" --layer Artwork --out "检查结果" -- "画框正面.psd" "画框近景.psd"
```

输出目录应事先不存在。对照用例可把第二行的 `Artwork` 改为 `Frame`，并换用另一个尚不存在的输出目录。本地预检只读标准 8 位 PSD 主文档的图层标记，无法判断透视、蒙版和裁切效果。正式批量制作前先试一款。

换成更多款式时，可参考[100 款 T 恤按 SKU 分文件夹的验收过程](../sku-folders/)。该次使用工作台的三份样机，与本页上传两份自有 PSD 的实验分开记录。
