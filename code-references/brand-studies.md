# 真实品牌邮件：从画面定位到代码

以下 6 组复用现有截图与研究 HTML，新增的是代码定位和分析。原研究版已经替换文案/URL，并清除主动内容及条件注释；不能据此验证原邮件 Outlook 分支，也不能当作原品牌可发送源码。

| 视觉案例 | 画面结构 | 源码入口 | 借鉴重点 |
| --- | --- | --- | --- |
| Headspace E01 | 品牌色主区、插画与白底说明 | ../references/legacy-v2/html/E01.html：mfz / mpx / mlh 类 | 手机字号、内距和行高分别调整，图像与真实正文共同承载优惠 |
| MOO E08 | 场景主图、三栏产品和承诺带 | ../references/legacy-v2/html/E08.html：colsplit / nomob / 190px 列 | 商品密度、列间距与移动堆叠，不套通用功能卡 |
| Hermès E17 | 摄影主导、轻说明、双栏陈列 | ../references/legacy-v2/html/E17.html：m_w50p / m_w95p | 图文比例和细按钮层级；字体与图片须换成当前品牌 |
| Away E18 | 连贯色块、分组商品、独立移动素材 | ../references/legacy-v2/html/E18.html：mobile-only / desktop-only | 区块背景连续性、素材显隐和重复 CTA 的一致性 |
| Rains E29 | 编辑式摄影、成对图片、短说明 | ../references/legacy-v2/html/E29.html：mj-column-per-50 / mj-full-width-mobile | 在单栏与双栏之间建立节奏；研究稿超过 100 KB，不能整套照搬 |
| House of Hackney E30 | 品牌刊头、大图与连续章节 | ../references/legacy-v2/html/E30.html：row-content / stack / 695px 断点 | 统一背景承接章节，桌面固定宽度配合移动重排 |

逐条源码行号、具体锚点、完整图及使用边界见 index.json 中 brand_studies。已复核桌面整封缩览与上述代码段，手机截图已关联，未完成逐图渲染对照。不要把“缩览看过”写成像素级还原验收。
