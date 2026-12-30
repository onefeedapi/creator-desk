# OneFeedAPI Creator Desk · 自媒体编辑工作流

[English · Five Python reports for RedNote, Douyin, WeChat, social listening and subtitles](RESEARCH.md)

## 从已有文件开始 · Start with saved files

| 输入 / Input | 需要回答的问题 / Decision |
| --- | --- |
| [字幕与片长 / Captions and runtime](caption-review/SKILL.md) | 字幕越界或重叠了吗？ / Which cues need review? |
| [两份话题导出 / Two hashtag exports](hashtag-overlap/SKILL.md) | 第二组新增几条？ / How many videos are new to the sample? |
| [历史报价 / Campaign quote](sponsor-break-even/SKILL.md) | 保本至少要几单？ / How many orders cover costs? |
| [两版文章 / Article snapshots](wechat-reissue/SKILL.md) | 改了标题还是新文章？ / Was the same article renamed? |
| [作品数据 / Video metrics](pitch-evidence/SKILL.md) | 去掉最高播放量后结论还成立吗？ / Does the pitch survive removal of the top clip? |

仅列出可选技能 / Preview the available skills with `npx skills add onefeedapi/creator-desk --list`.

如另外发起实时查询，按请求分别结算。失败的请求不扣费，已成功的页面仍独立计费。成功返回空列表可能产生费用。重试前先核对请求号和[价目表](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=creator-desk)。

For optional live queries, failed requests are free. Previously successful pages are billed individually, including empty pages where applicable. Check the request ID and [pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=creator-desk) before retrying.

用现有素材做编辑决策。每个技能有可手算的验收样例，默认离线，无需凭据。

在本地运行 `python3 check.py` 可复算下方五个案例。也可运行 `python3 -m unittest` 检查空样本、重复 ID、零毛利和缺失时间戳。

Run `python3 check.py` to reproduce all five examples offline. Run `python3 -m unittest` for edge cases.

Use saved inputs only. Each workflow includes a worked example. No keys or live calls required.

## [爆款选题证据核验 · Validate an editorial pitch](pitch-evidence/SKILL.md)

A single breakout clip can distort a topic ranking. Report unique authors and rerun the median without the top clip.

同一作者的两条视频播放 100 和 9000，另一作者播放 120。三条作品、两位作者，移除 9000 后中位数为 110。应核查异常高点，不能据此断言整个品类上涨。

`npx skills add onefeedapi/creator-desk --skill pitch-evidence`

[查看方法](https://onefeedapi.com/zh/answers/keyword-viral-content-ranking-api/?utm_source=github&utm_medium=readme&utm_campaign=creator-desk&utm_content=pitch-evidence) · [Guide](https://onefeedapi.com/answers/keyword-viral-content-ranking-api/?utm_source=github&utm_medium=readme&utm_campaign=creator-desk&utm_content=pitch-evidence)

## [星图投放保本测算 · Estimate sponsorship break-even](sponsor-break-even/SKILL.md)

Include licensing fees and round required orders up before calculating the conversion threshold.

报价 2400 元，授权 300 元，单笔贡献 41 元，中位播放量 11000。至少 66 单，约为播放量的 0.60%。这里计算的是门槛，未承诺实际销量。

`npx skills add onefeedapi/creator-desk --skill sponsor-break-even`

[查看方法](https://onefeedapi.com/zh/answers/douyin-xingtu-api/?utm_source=github&utm_medium=readme&utm_campaign=creator-desk&utm_content=sponsor-break-even) · [Guide](https://onefeedapi.com/answers/douyin-xingtu-api/?utm_source=github&utm_medium=readme&utm_campaign=creator-desk&utm_content=sponsor-break-even)

## [话题重叠度与新增素材 · Measure overlap between two hashtag samples](hashtag-overlap/SKILL.md)

Compare unique video IDs before expanding a research sample. Preserve leading zeroes.

甲组 01、02、02；乙组 02、03、04。并集 4 条，重合 1 条，占 25%。乙组新增 03、04。

`npx skills add onefeedapi/creator-desk --skill hashtag-overlap`

[查看方法](https://onefeedapi.com/zh/apis/douyin/hashtags/videos/list/?utm_source=github&utm_medium=readme&utm_campaign=creator-desk&utm_content=hashtag-overlap) · [Guide](https://onefeedapi.com/apis/douyin/hashtags/videos/list/?utm_source=github&utm_medium=readme&utm_campaign=creator-desk&utm_content=hashtag-overlap)

## [公众号修订与转载核对 · Track revisions across article snapshots](wechat-reissue/SKILL.md)

Treat a changed headline and a new article as separate events. Do not infer deletion from a partial feed.

旧表 A 是春季指南，B 是采购单。新表 A 是春季指南第二版，C 是采购单。A 为标题变化，C 是新增链接，B 本次未见。B 与 C 需人工核对正文。

`npx skills add onefeedapi/creator-desk --skill wechat-reissue`

[查看方法](https://onefeedapi.com/zh/guides/wechat-official-account-articles/?utm_source=github&utm_medium=readme&utm_campaign=creator-desk&utm_content=wechat-reissue) · [Guide](https://onefeedapi.com/guides/wechat-official-account-articles/?utm_source=github&utm_medium=readme&utm_campaign=creator-desk&utm_content=wechat-reissue)

## [视频号字幕时间轴验收 · Check caption timing before publishing](caption-review/SKILL.md)

Flag overlapping or out-of-range captions and retain the original text for review.

视频 6 秒。第一段 0 到 2.5 秒，第二段 2.3 到 6.1 秒。重叠 200 毫秒，末尾越界 100 毫秒。交付待核对序号 2，保留原字幕。

`npx skills add onefeedapi/creator-desk --skill caption-review`

[查看方法](https://onefeedapi.com/zh/tools/wechat-channels-transcript/?utm_source=github&utm_medium=readme&utm_campaign=creator-desk&utm_content=caption-review) · [Guide](https://onefeedapi.com/tools/wechat-channels-transcript/?utm_source=github&utm_medium=readme&utm_campaign=creator-desk&utm_content=caption-review)

[用公众号文章搜索准备一组素材](https://onefeedapi.com/console/?utm_source=github&utm_medium=readme&utm_campaign=creator-desk&capability=wechat.posts.search) · [Prepare a WeChat search](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=readme&utm_campaign=creator-desk&capability=wechat.posts.search)

只需已有样本时，直接用上面的离线练习。Opening the console does not run a search.
