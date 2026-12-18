# 小红书评论批量导出 · RedNote comments to CSV and JSON

支持笔记链接或 ID。只取一级评论，基础脱敏后仍需人工复核。

Export top-level comments for one note. Review the masked output before sharing.

也可以用 --query NAME 替换来源参数，搜索首页后按编号选择一个结果。搜索会单独计费。Use --pick N for an explicit 1-based selection. Pages are limited per run. The CSV survives interruption.

```sh
python3 export.py --demo --out offline
python3 export.py --dry-run --url "https://www.xiaohongshu.com/explore/NOTE_ID" --max-price 0.02 --max-budget 0.10 --max-pages 5
```

**Live mode · 真实模式** — Install `python3 -m pip install onefeedapi`, set `ONEFEED_API_KEY` in your environment, replace example values and change `--dry-run` to `--live`. Use a new output directory for each run. The estimate is a ceiling, not a quote. The server can reject low caps. Empty results and some errors may incur charges.

默认不联网。单次上限与本次运行的总预算均以美元计。剩余额度不足单次上限时提前停止。超时或回执异常不自动重试，重跑前请先核对账单。旧版 report.py 命令独立于新版预算控制。

[Console · 控制台](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export) · [Pricing · 定价](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export)

## Xiaohongshu comments to CSV

小红书评论导出。输入保存的评论页，按评论编号去重，省略作者字段，初步遮盖邮箱和中国大陆手机号。自由文本仍可能包含隐私，分享前请人工复核。 Export comment text and engagement with basic contact masking. Review free text before sharing.

## Offline demo · 离线运行

Python 3.9+ with the standard library. Uses synthetic records by default. No API key or network access.

```sh
python3 -m unittest
python3 report.py --out demo.csv
```

## Saved responses · 使用已有响应

Save each successful API JSON response as a separate UTF-8 file containing data.items. Keep private data outside version control. Existing output files are never overwritten.

```sh
python3 report.py private/page1.json private/page2.json --out result.csv
```

[OneFeedAPI Console](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export) · [xiaohongshu.notes.comments.list](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export)

脚本不发起请求。获取新数据可能按页计费，请先核对[价格](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export)。
