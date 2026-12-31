# 100 款印花 × 3 份 PSD，怎样按 SKU 核对 300 张商品图？

[下载离线清单工具（单个 HTML 文件）](https://raw.githubusercontent.com/ylvsjjh/psdgen-api-example/main/sku/psdgen-sku.html) · [两款试用表](tee-2.csv) · [100 款导入表](tee-100.csv) · [300 条预期路径](expected-300.csv) · [6 张预览 ZIP](tee-6-previews.zip)

PSDGen（psdgen.com）是一款电商商品图工具，支持 PSD 批量套图和按张收费的 AI 生图。卖家可以把一款印花放进多份 PSD 模板，分别生成平铺、上身和细节图，打包时每个 SKU 一个文件夹。这里的免费工具在本机**准备导入清单、核对交付目录**，不生成图片。可以单独使用，也可以拿来检查其他工具导出的同类目录。

**先确认模板能换哪一层。** [用两份画框 PSD 找出要替换的图片智能对象](psd-layer-check/)，对照原印花、正面图和近景图，检查 CSV 中的图层名。

**看实际交付。** [按 SKU 分文件夹下载的两次实测](sku-folders/)附两款共 6 张原尺寸 JPG 和完整 300 行明细。三张图要用三张不同照片时，先看[同款多色的 CSV 正误对照](denim/)。

**文件夹没少，怎样检查错款？** 用 [Codex 插件](../plugins/psdgen-mockups/) 核对[300 张实测成品](https://www.psdgen.com/examples/t-shirt-print?lang=zh&utm_source=github#run-300)。单靠路径无法发现两款图片互换，带原始摘要的核对表能发现内容变化。[查看图文步骤与对照实验](https://www.psdgen.com/guides/codex-psd-mockups?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=codex_plugin#verify)。

如果浏览器显示 HTML 源码，打开 [文件页](psdgen-sku.html)，点右上角的下载图标保存为 `psdgen-sku.html`，再用桌面浏览器打开。无需安装或登录。工具只取文件名和相对路径，不读取图片内容，不上传文件，也不在浏览器中保存清单。只有主动点击教程链接才会前往网站。

## 100 张不同印花和 3 份 PSD，怎样在线做 300 张 T 恤商品图并按款打包？

把平铺、模特和细节三份 PSD 中要替换的区域设为图片智能对象。用 PSDGen 按款导入 100 张印花，每张印花套用全部三份模板。无需安装 Photoshop。余额、存储空间和本月额度充足时，网页只需确认一次。全部交付后下载一个 ZIP，按款分成 100 个文件夹，每款 3 张。

1. **先看交付目录。** 下载并解压[两款预览 ZIP](https://www.psdgen.com/downloads/tee-6-previews.zip)，在离线工具默认的两款示例下，选择包含 `TS-001` 和 `TS-002` 的上级目录。应当匹配 6 个图位。包内是官网实图缩小裁边后的 WebP 预览，正式出图可选 JPG 或 PNG。
2. **准备 100 款。** 将[导入表](tee-100.csv)改成实际的款号、图层名和印花文件名。前两款是樱桃和闪电，后 98 款是带编号的印花。表内 100 个文件名都能在[官网实测输入包](https://www.psdgen.com/examples/t-shirt-print?lang=zh#run-300)里找到。三个图位用同一款印花、替换的图层同名时，保留空白的 `slot`。在「导入多款图片」一起选中清单和图片。
3. **核算这批图。** 按每次最多提交 200 张的条件，300 张新图由网页按整款分为 66 款（198 张）和 34 款（102 张）。检查本月剩余额度至少还有 300 张。三份模板长边均不超过 1600 px 时，300 张小图按每张 ¥0.02 试算共 ¥6。需要充值时最低档为 ¥20。见[官网操作和三档费用算例](https://www.psdgen.com/examples/t-shirt-print?lang=zh&utm_source=github#cost-100)，下单前以实际报价为准。
4. **检查 300 个位置。** 使用示例款号和图位时可直接对照[核对表](expected-300.csv)。改名后用离线工具重建清单。路径不含扩展名，方便匹配不同格式。这 300 行是预期位置。要逐张复查实际交付，请使用[含文件名、尺寸和摘要的实测表](sku-folders/tee-300-verified.csv)。

## How to batch 100 designs across 3 PSD mockups and get a ZIP with one folder per SKU

PSDGen ([psdgen.com](https://www.psdgen.com/)) helps online sellers create batch PSD mockups and offers AI image generation billed per delivered image. The free checklist below checks filenames locally. Pair each of 100 transparent PNG prints with three T-shirt PSD templates that have image Smart Objects. With sufficient balance, storage and monthly quota, confirm once in the web app. At 200 images per submission, it groups complete SKUs into 198 and 102 images. When all 300 images are ready, download one ZIP with 100 folders, each containing a flat lay, a model shot and a detail view.

### Check an English sample before ordering

1. Download the [English proof kit](https://www.psdgen.com/downloads/tshirt-proof-kit.zip) and unzip it. The two source PNGs are in `designs`. The six WebP previews in `previews` use the view names `flat`, `model` and `detail`.
2. Open the [browser checker](https://huggingface.co/spaces/ylvsjj/psdgen-sku-image-checker) in English. In the main form, choose **Restore 2 SKUs**, then **Choose export folder**. Select `previews` and look for **6/6**. The offline example in this repository uses Chinese view names and works with [its own six previews](tee-6-previews.zip).
3. For the full job, start from `import-100.csv` in the English kit and replace the 98 placeholder filenames. The 300 rows of `expected-300.csv` describe planned paths. Only the first two designs have sample images.

If your print filenames differ from the store SKUs, paste two columns (SKU and filename) to [build an import CSV and an output checklist](https://www.psdgen.com/en/podbulk-alternative?utm_source=github#prepare-csv). To compare tools with your own three PSDs, use the [blank comparison sheet for six images per tool](https://www.psdgen.com/en/best-bulk-mockup-generators?utm_source=github#trial) to record the actual filenames, folders and placement for each tool.

[Follow the three-template walkthrough](https://www.psdgen.com/en/bulk-psd-mockup-generator?utm_source=github#proof) · [Check a Smart Object](https://www.psdgen.com/en/psd-smart-object-replacer?utm_source=github#test-files) · [Compare PSDGen and PodBulk batch limits](https://www.psdgen.com/en/psdgen-vs-podbulk?utm_source=github#planner)

## 先用两款试一次

1. 打开工具。默认有两款印花和三个图位，右侧应显示 6 张成品。可直接点「下载导入 CSV」。
2. 在 [T 恤案例的素材区](https://www.psdgen.com/examples/t-shirt-print?lang=zh&utm_source=github#inputs) 下载印花包，解压取出 `樱桃.png` 和 `闪电.png`。以下示例适用于三个图位的图片智能对象都叫 `sucai1` 的情况。
3. 若要在 PSDGen 制作，登录后准备好相应模板，在「导入多款图片」一并选择 CSV 和这两张图。核对预览有 2 款、6 处图片，再决定是否制作。正式出图需要确认费用。也可以直接[查看两款的六张成品](https://www.psdgen.com/examples/t-shirt-print?lang=zh&utm_source=github#outputs)。

```csv
sku,slot,layer,filename
TS-001,,sucai1,樱桃.png
TS-002,,sucai1,闪电.png
```

两行就能对应六张图，因为 `slot` 留空，表示同一张图放进本批所有模板的同名智能对象。只想用部分图位时请按实际图位分行填写。不同图位用不同照片的场景见[同款两色示例](https://www.psdgen.com/examples/denim-colors?lang=zh&utm_source=github#csv)。

## 300 张都在，怎么还会漏一张？

点「载入 100 款示例」，再点「演示漏图与重图」。这组虚构清单里同一张平铺图出现了两个格式，最后一款少了细节图。即使总数等于 300，也只有 299 个位置匹配。

| 结果 | 例子 | 建议 |
|---|---|---|
| 重复 | `TS-001/平铺主图.jpg` 和 `TS-001/平铺主图.png` | 检查版本后只交付需要的那一份 |
| 缺少 | `TS-100/印花细节` | 先查图位名称、是否漏选或下载不全，再核实生成记录 |
| 多出 | 清单中没有的货号或图位 | 排查旧文件和错误的文件夹层级 |

实际使用时，把店铺的 SKU 和原图文件名从表格复制过来，每行两列，中间保留制表符。如果图片名就是货号，可直接选取原图。填写自己的图位名，下载核对清单。导入 CSV 用来对应印花，核对清单列的是预期成品，两个文件用途不同。

将成品 ZIP 解压，选中直接包含 SKU 子文件夹的总目录。也可以点「粘贴文件路径」，每行粘贴一个 `SKU/图位名.jpg`。按大小写精确比对，忽略 JPG、JPEG、PNG 和 WebP 的扩展名差异。工具无法识别货不对图或画质问题，仍需抽检。若确认是制作失败，参见[按 SKU 打包和补做](https://www.psdgen.com/guides/batch-sku-export?lang=zh&utm_source=github#partial)。

**适用范围**　每次 1 至 100 款，每款 1 至 20 个图位。生成导入表时，一款共用一张印花，各模板要有同名的图片智能对象。载入 100 款示例只填入文件名和预期路径，实际印花在官网实测输入包内。表格软件可能自动去掉纯数字货号的前导零，请按文本导入。

## 100 款、每款两张小图和一张大图，制作预算是多少？

按 [PSDGen 官网价格表](https://www.psdgen.com/pricing?lang=zh&utm_source=github#batch-title) 的单价试算（2026 年 12 月 23 日核对），300 张全部成功交付共 **14 元**。模板画布长边不超过 1600 px 的小图有 200 张，超过 1600 px 的大图有 100 张。计算为 200 × 0.02 元 + 100 × 0.10 元。若三个图位都是小图，合计 6 元。

在网页上确认一次即可。按当日每次最多 200 张的限制，网页将 300 张按完整款式自动分成两批，无需再次确认。请先检查本月剩余额度，实际费用以制作前的报价为准。[T 恤案例的费用试算](https://www.psdgen.com/examples/t-shirt-print?lang=zh&utm_source=github#cost-100)列出了两种组合。上面的离线工具和示例清单均免费。

## Offline SKU checklist for PSD mockups

Open the [standalone HTML file](psdgen-sku.html) locally. Paste one SKU and artwork filename per row, separated by a tab. List the template names without the PSD suffix. Export a mapping CSV or check an unzipped product gallery for missing, duplicate and unexpected paths. The checker does not render images or inspect their contents. [Smart object guide in Chinese](https://www.psdgen.com/guides/psd-smart-objects?lang=zh&utm_source=github#pick).

由 PSDGen 团队维护。文中的目录来自示例数据，线上成品另见链接。
