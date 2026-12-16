# Xiaohongshu comments to CSV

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
