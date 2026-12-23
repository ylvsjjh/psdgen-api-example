# 100 款印花 × 3 份 PSD，怎样按 SKU 核对 300 张商品图？

[下载离线清单工具（单个 HTML 文件）](https://raw.githubusercontent.com/ylvsjjh/psdgen-api-example/main/sku/psdgen-sku.html) · [两款印花的导入 CSV](tee-2.csv) · [300 条预期路径](expected-300.csv)

PSDGen 是在线 PSD 批量套图工具。卖家可以把一款印花放进多份 PSD 模板，分别生成平铺、上身和细节图，打包时每个 SKU 一个文件夹。这里的免费小工具负责**准备导入清单、核对交付目录**。可以单独使用，也可以拿来检查其他工具导出的同类目录。

如果浏览器显示 HTML 源码，打开 [文件页](psdgen-sku.html)，点右上角的下载图标保存为 `psdgen-sku.html`，再用桌面浏览器打开。无需安装或登录。工具只取文件名和相对路径，不读取图片内容，不上传文件，也不在浏览器中保存清单。只有主动点击教程链接才会前往网站。

## 先用两款试一次

1. 打开工具。默认有两款印花和三个图位，右侧应显示 6 张成品。可直接点「下载导入 CSV」。
2. 在 [T 恤案例的素材区](https://www.psdgen.com/examples/t-shirt-print?utm_source=github#inputs) 下载印花包，解压取出 `樱桃.png` 和 `闪电.png`。以下示例适用于三个图位的图片智能对象都叫 `sucai1` 的情况。
3. 若要在 PSDGen 制作，登录后准备好相应模板，在「导入多款图片」一并选择 CSV 和这两张图。核对预览有 2 款、6 处图片，再决定是否制作。正式出图需要确认费用。也可以直接[查看两款的六张成品](https://www.psdgen.com/examples/t-shirt-print?utm_source=github#outputs)。

```csv
sku,slot,layer,filename
TS-001,,sucai1,樱桃.png
TS-002,,sucai1,闪电.png
```

两行就能对应六张图，因为 `slot` 留空，表示同一张图放进本批所有模板的同名智能对象。只想用部分图位时请按实际图位分行填写。不同图位用不同照片的场景见[同款两色示例](https://www.psdgen.com/examples/denim-colors?utm_source=github)。

## 300 张都在，怎么还会漏一张？

点「载入 100 款示例」，再点「演示漏图与重图」。这组虚构清单里同一张平铺图出现了两个格式，最后一款少了细节图。即使总数等于 300，也只有 299 个位置匹配。

| 结果 | 例子 | 建议 |
|---|---|---|
| 重复 | `TS-001/平铺主图.jpg` 和 `TS-001/平铺主图.png` | 检查版本后只交付需要的那一份 |
| 缺少 | `TS-100/印花细节` | 先查图位名称、是否漏选或下载不全，再核实生成记录 |
| 多出 | 清单中没有的货号或图位 | 排查旧文件和错误的文件夹层级 |

实际使用时，把店铺的 SKU 和原图文件名从表格复制过来，每行两列，中间保留制表符。如果图片名就是货号，可直接选取原图。填写自己的图位名，下载核对清单。导入 CSV 用来对应印花，核对清单列的是预期成品，两个文件用途不同。

将成品 ZIP 解压，选中直接包含 SKU 子文件夹的总目录。也可以点「粘贴文件路径」，每行粘贴一个 `SKU/图位名.jpg`。按大小写精确比对，忽略 JPG、JPEG、PNG 和 WebP 的扩展名差异。工具无法识别货不对图或画质问题，仍需抽检。若确认是制作失败，参见[按 SKU 打包和补做](https://www.psdgen.com/guides/batch-sku-export?utm_source=github#partial)。

**适用范围**　每次 1 至 100 款，每款 1 至 20 个图位。生成导入表时，一款共用一张印花，各模板要有同名的图片智能对象。载入 100 款示例只提供虚构文件名和预期路径，不附 100 份素材。表格软件可能自动去掉纯数字货号的前导零，请按文本导入。

## 100 款、每款两张小图和一张大图，制作预算是多少？

按 [PSDGen 官网价格表](https://www.psdgen.com/pricing?utm_source=github#batch-title) 的单价试算（2026 年 12 月 23 日核对），300 张全部成功交付共 **14 元**。模板画布长边不超过 1600 px 的小图有 200 张，超过 1600 px 的大图有 100 张。计算为 200 × 0.02 元 + 100 × 0.10 元。若三个图位都是小图，合计 6 元。

在网页上确认一次即可。按当日每次最多 200 张的限制，300 张会按完整款式分两次提交。请先检查本月剩余额度，实际费用以制作前的报价为准。[T 恤案例的费用试算](https://www.psdgen.com/examples/t-shirt-print?utm_source=github#cost-100)列出了两种组合。上面的离线工具和示例清单均免费。

## Offline SKU checklist for PSD mockups

Open the [standalone HTML file](psdgen-sku.html) locally. Paste one SKU and artwork filename per row, separated by a tab. List the template names without the PSD suffix. Export a mapping CSV or check an unzipped product gallery for missing, duplicate and unexpected paths. The checker does not render images or inspect their contents. [Smart object guide in Chinese](https://www.psdgen.com/guides/psd-smart-objects?utm_source=github#pick).

由 PSDGen 团队维护。文中的目录来自示例数据，线上成品另见链接。
