# Email Studio

为不同产品、品牌与行业制作邮件的 Agent 工作仓库。用户用一句需求即可开始，Logo、产品图或官网等资料按需要补充，按「需求 → 参考 → 文案与方案 → 整封小样 → 调整 → HTML → 链接 → 初交付 → 资源替换 → 验收」协作。

## 开始使用

- [Agent 工作规则](AGENTS.md) / [可复制的项目说明](agent/project-instructions.md)
- [对话中的品牌资料接收](docs/brand-intake.md)：上传素材即可开始，无须先建档或填写配置
- [主题配图与 AIGC](docs/visual-assets.md)：明确主题主视觉、素材处理与整封小样的区别
- [十步流程](docs/workflow.md)：每步输入、交付和确认范围
- [品牌档案结构](brands/README.md)：需要长期复用时独立保存，各品牌不混用
- [参考索引](references/index.json) / [离线图库](references/gallery.html)
- [本轮新增参考](docs/references-added-2026-12-04.md)：11 封完整邮件与具体借鉴点
- [代码参考库](code-references/README.md) / [源码与拆解索引](code-references/index.json) / [设计到代码](docs/design-to-code.md)
- [代码骨架索引](templates/index.json) / [组件](components/README.md)
- [链接替换](docs/link-configuration.md) / [验收范围](docs/validation-levels.md)
- [历史示例](examples/README.md)：独立保留原活动，不能成为新品牌默认值

## 当前实际资料（2026-12-04）

| 资料 | 数量与边界 |
| --- | --- |
| 完整邮件参考 | 43 案；原有 32 案，本轮新采集 11 案 |
| 平台截图 | 43 张桌面图、38 张手机图；完整尺寸保留为 WebP |
| 代码参考 | 52 份 HTML：30 份既有研究版＋22 份新开源源码；新增 6 组图码分析引用既有研究版 |
| 通用工程骨架 | 3 套：生日权益、分步启用、交易摘要；品牌/语言/色彩/内容为占位 |
| 工程组件 | 10 个；不重复计为完整模板 |
| 历史活动 | 1 套完整活动与素材，隔离保存；原确认仅适用于该活动 |

模板尚需按当前确认设计和品牌配置，未做真实邮箱测试。参考入库不代表用户认可、已取得转化数据或可复制其素材。

## 使用例子

> 我上传了我们品牌的 Logo 和 IP。请帮我制作一封给新用户的欢迎邮件，面向台湾和香港，先确认缺失的信息，再从参考库找 2–3 个合适案例。

> 这次换成一家英语市场的家居品牌，我会提供新的 Logo 和产品照片。请制作购物车挽回邮件，不继承前一个品牌的资料。

仓库接入具备读写能力的工作环境后，要求遵循根目录 AGENTS.md。联网、生图及预览仍取决于当前会话能力；保存这些文件不代表已经发布独立 Agent 或修改项目设置。

## 本地检查

```bash
python scripts/preflight.py
python scripts/check_code_references.py
python -m unittest discover -s tests
python scripts/search_references.py --email-type winback --limit 3
python scripts/search_references.py --industry 家居 --limit 3
python scripts/configure_email.py --help
```

以上检查和检索仅用 Python 标准库。静态预览另需 requirements-preview.txt，不能替代实际收件验收。下载整个仓库后打开 references/gallery.html 可离线浏览；GitHub 文件页不会运行交互图库。

正式邮件图片需要公开 HTTPS 地址；上传到对话或保存在私有仓库不会自动变成图片托管。缺地址时先交付占位稿，后续按用户映射替换。

本轮代码参考更新：22 份源码来自 5 个开源项目，已锁定版本并保存许可。源码静态核验通过，浏览器与真实邮箱测试未完成。案例图和布局样本的证据范围各自注明。

开工信息采用渐进式了解，通常每轮只补问 1–2 个关键问题；内部记录不转成用户问卷。待执行的体验验收场景见 docs/agent-usability-scenarios.md。
