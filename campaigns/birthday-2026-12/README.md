# 生日礼包邮件｜台港繁中

用户已认可 `approved-design-mobile.png` / `approved-design-desktop.png` 对应的设计并要求编码。正式按钮、退订与公开配图地址按用户要求保留占位。

- `SeerQ-Birthday-Email.html`：正式模板正文，变量等待邮件平台配置。
- `SeerQ-Birthday-Preview.html`：图片内嵌的浏览器预览，演示名“小悠”，不作为正式寄送稿。
- `assets/`：6 份独立配图；图片托管到公开 HTTPS 地址后再配置。
- `links.json`：可填写统一素材目录或每张图独立地址，空值保持原占位。
- `brief.json` / `status.json`：本次事实与确认范围。
- `preview-*.png` / `validation.json`：静态排版证据，非实际邮箱收件测试。

主题：生日快樂！你的專屬好禮，陪你探索新一歲 🎂
预览：測算 5 折券、諮詢 8.8 折券與更多生日好禮已備妥，為你在意的事找點方向。

配置示例：先复制并填写 links.json，再运行：
```bash
python scripts/configure_email.py --config campaigns/birthday-2026-12/links.json --output /tmp/SeerQ-Birthday-Configured.html
```

{{user_name}} 保留为平台的逐收件人变量；请按平台语法映射并设置空值默认称呼。

迁入仓库时把正常 HTML 按钮放在条件注释外，避免注释清理后丢失唯一 CTA。实际 Outlook/Gmail/Apple Mail 的收件效果仍需单独验证。
