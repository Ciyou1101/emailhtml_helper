# 品牌资料与隔离

用户可直接在对话中上传品牌素材并开始制作，见 ../docs/brand-intake.md；无须预建档案。需要长期保存时，每个品牌在 `brands/<brand-id>/` 独立保存 `profile.json` 和素材。以 `_template/profile.json` 为结构起点，先记录已知事实，未知值留空；内部结构由 Agent 维护，用户无需填写长表。

活动以 `campaigns/<campaign-id>/brief.json` 的 `brand_id` 明确选择品牌，不提供全局默认。开始新品牌时不继承别人的 Logo、配色、IP、语言、承诺、链接或个人偏好。确认内容变更后更新该品牌的资料及证据，不覆盖其他品牌。

`examples/` 中的历史品牌和活动只用于显式选用的示范，不能自动加载。第三方参考也不是当前品牌素材。
