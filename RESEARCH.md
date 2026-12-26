# Five local reports for Chinese social platforms

Run the commands in the repository root with Python 3.9 or later. Each reads fictional samples and writes a result file. No keys, network access or additional charges. To use your own export, add its JSON path immediately before the > symbol.

| Task | Command | How to interpret the sample |
| --- | --- | --- |
| [RedNote influencer research](https://onefeedapi.com/apis/xiaohongshu/users/notes/list/) | python3 research.py rednote > notes.json | 32 saves over 80 likes gives 40 per hundred. The other post has no valid denominator. Compare multiple notes before ranking a creator. |
| [Douyin competitor monitoring](https://onefeedapi.com/apis/douyin/users/videos/list/) | python3 research.py douyin > new.json | Supply before and after snapshots of the same creator. Only clip 12 is new to the sample. Absence does not prove deletion. |
| [WeChat article archive](https://onefeedapi.com/apis/wechat_mp/accounts/articles/list/) | python3 research.py wechat > articles.json | Duplicate IDs count once. This is a source index with dates and links, without article bodies. |
| China social listening | python3 research.py listening > themes.json | Group comment pages by platform. Count each term once per comment. These are literal mentions, not sentiment or a population estimate. |
| [Chinese video transcription](https://onefeedapi.com/apis/wechat_channels/videos/transcript/get/) | python3 research.py transcript > captions.srt | Feed a completed transcript with start and end in seconds. The first cue begins at 1.9 seconds. Never share the private job token. |

Each array in [samples.json](samples.json) also accepts a complete response containing data.items. To resume, keep each page separately and record the last cursor privately. Never include credentials in saved examples. [Automate with n8n](https://github.com/onefeedapi/n8n-nodes-onefeedapi/tree/main/examples/research) or [inspect Actor input examples](https://github.com/onefeedapi/onefeedapi-apify/blob/main/RESEARCH.md). Live requests are billed separately. Review the price cap before each fetch.
