# SeerQ Email Studio

SeerQ 邮件制作 Agent 的规则与资料仓库。按「需求 → 参考 → 文案/方向 → 整封小样 → 调整 → HTML → 链接 → 初交付 → 替换 → 验收」推进。

## 当前实际可用内容
- [Agent 规则](AGENTS.md) / [十步工作流](docs/workflow.md)。
- [品牌事实与来源](brand/README.md)。
- [32 案来源索引](references/index.json)：30 个历史案例＋2 个本次生日参考；可按来源 URL 查阅。
- [生日 HTML](campaigns/birthday-2026-12/SeerQ-Birthday-Email.html)、活动事实与占位链接配置。
- [反馈记录](reviews/birthday-2026-12.md)、[扩充清单](docs/coverage-and-backlog.md)。
- [可用于项目的说明草稿](agent/project-instructions.md)。

## 迁移状态
工作环境在完整目录提交前断开。当前仅将可以通过连接器恢复的核心文件提交到 main；完整离线图库、30 份研究 HTML、配图和原工具脚本尚未确认提交。不能把此前上传的图像对象当成已经完成入库。
详情见 [导入状态与恢复路径](docs/import-status.json)。原始资料包和已交付生日素材仍保存在原资料存档，未丢失已确认的源内容。

## 如何使用
接入本仓库后要求遵循 AGENTS.md。先检索索引再实际查看少量候选图，不自动加载整库。参考内容不等于用户认可或模型已经训练完成。

新邮件不得默认沿用生日优惠与链接。缺链接可以保留占位；正式邮件图片需公开 HTTPS 地址，私有仓库页面不是邮件图片托管地址。
静态检查不等于真实邮箱收件测试。写入仓库不自动修改 ChatGPT 项目设置或安装 Agent。
