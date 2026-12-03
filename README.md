# SeerQ Email Studio

面向 SeerQ 的邮件制作 Agent 工作仓库。按「需求 → 参考 → 文案与方案 → 整封小样 → 调整 → HTML → 链接 → 初版交付 → 资源替换 → 验收」推进。

## 从这里开始

- [Agent 执行规则](AGENTS.md)：每次开始邮件任务先读。
- [十步工作流](docs/workflow.md)：每步输入、输出、确认与状态。
- [品牌事实与素材](brand/README.md)：Logo、Masters、使用范围。
- [参考索引](references/index.json) / [本地图片目录](references/gallery.html)：32 个完整邮件参考案例。
- [代码模板索引](templates/index.json)：当前 1 套 SeerQ 生日邮件；研究代码与正式模板分别归档。
- [组件目录](components/README.md)：10 个可复用邮件 HTML 组件。
- [生日邮件案例](campaigns/birthday-2026-12/README.md)：已确认视觉、HTML、配图、预览与链接配置。
- [扩充清单](docs/coverage-and-backlog.md)：按实际缺口扩展，避免重复统计。
- [反馈记录](reviews/birthday-2026-12.md)：用户认可、否定与助手分析分别保存。

## 本次导入范围（2026-12-01）

| 资料 | 数量与证据 |
| --- | --- |
| 历史完整邮件参考 | 恢复 30 案：30 份研究 HTML、30 张桌面图、29 张平台手机图及个案说明 |
| 本次对话中的生日参考 | 2 案：Nike、3rd Ritual；保存完整参考图预览和来源，未取得其研究 HTML |
| SeerQ 代码模板 | 1 套生日邮件；用户确认视觉，代码静态检查通过，链接保留占位 |
| HTML 组件 | 10 个工程组件；不是 10 套已被用户认可的视觉模板 |
| 品牌与福利素材 | 2 份品牌来源图、6 份邮件使用素材；含复用的原始 IP 与 Logo |

这次是资料迁移与 Agent 基础搭建。恢复的历史案例不计为新采集，不能宣称新增 30 种全新设计。入库也不代表用户逐张认可、代码已通过真实邮箱测试，或模型已经训练完成。

## 在网页 Codex 中使用

将本仓库接入 Codex 的工作环境后，在任务中要求遵循根目录 `AGENTS.md`。仓库保存规则和资料，是否能生图、联网、预览或写入其他服务，仍取决于当前会话实际可用能力。

示例：

> 按 AGENTS.md 帮我做一封 SeerQ 召回邮件，台港繁中，先确认需求，再从 references/index.json 找适合的完整案例。不要沿用生日礼包的优惠。

## 本地检查

```bash
python scripts/preflight.py
python scripts/search_references.py --query 生日 --limit 3
python scripts/configure_email.py --help
```

上述脚本只依赖 Python 标准库。静态图片预览脚本另见 `requirements-preview.txt`；静态渲染不能替代真实邮箱验收。

正式邮件图片应使用公开可访问的 HTTPS 地址；私有仓库页面不是邮件图片托管地址。链接未填时可以继续制作和交付草稿。

参考图导入时保留原尺寸，转为 WebP 轻量预览；见 provenance.json 的转换记录。正式邮件配图仍为 PNG/JPEG。

## 2026-12-03 导入续作

工作环境恢复后，完成离线参考图、30 份研究 HTML、品牌素材、组件和工具脚本迁移；见 docs/import-status.json。仓库提供规则与资料基础，尚未自动修改 ChatGPT 项目设置或发布独立 Agent。
