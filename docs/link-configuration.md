# 链接配置

必须显式指定输入文件，无品牌或活动默认值。

```bash
python scripts/configure_email.py --input campaigns/demo/email.html --config campaigns/demo/links.json --output campaigns/demo/email-configured.html
```

`urls` 将任意命名的 URL 占位符映射到按钮、退订或正文链接；`image_urls` 将图片占位符映射到独立 HTTPS 地址。多个 CTA 可分别命名，例如 primary_cta_url、help_url。留空则保留占位。键必须对应源文件占位，拼写错误会报错。

旧式共享图片目录可用 `asset_base_url`，也可在 image_urls 中用相对文件名覆盖 `{{asset_base_url}}/文件名`。逐图覆盖优先。图片和点击地址分开验证，URL 查询参数正确转义。

报告区分剩余链接占位和内容占位。可通过 personalization_fields 显式列出交由邮件平台填入的个性化变量；不假定任何平台变量。URL 仅做格式检查，不代表已验证资源可访问或完成收件测试。
