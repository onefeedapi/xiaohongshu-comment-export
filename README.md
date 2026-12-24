# 小红书评论批量导出 CSV 与 JSON · Export Xiaohongshu (RedNote) comments to CSV and JSON

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=readme_zh&capability=xiaohongshu.notes.comments.list) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=readme_en&capability=xiaohongshu.notes.comments.list) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=readme_en)

| 中文接口文档 | API reference |
|---|---|
| [小红书笔记搜索](https://onefeedapi.com/zh/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=reference_zh) | [Xiaohongshu note search](https://onefeedapi.com/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=reference_en) |
| [小红书笔记评论](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=reference_zh) | [Xiaohongshu note comments](https://onefeedapi.com/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=reference_en) |

支持笔记链接或 ID。只取一级评论，基础脱敏后仍需人工复核。

Export top-level comments for one note. Review the masked output before sharing.

也可以用 --query NAME 替换来源参数，搜索首页后按编号选择一个结果。搜索会单独计费。Use --pick N for an explicit 1-based selection. Pages are limited per run. The CSV survives interruption.

```sh
python3 export.py --demo --out offline
python3 export.py --dry-run --url "https://www.xiaohongshu.com/explore/NOTE_ID" --max-price 0.02 --max-budget 0.10 --max-pages 5
```

**Live mode · 真实模式** — Install `python3 -m pip install onefeedapi`, set `ONEFEED_API_KEY` in your environment, replace example values and change `--dry-run` to `--live`. Use a new output directory for each run. The estimate is a ceiling, not a quote. The server can reject low caps. Successful empty pages may use credits. Failed requests are free.

默认不联网。单次上限与本次运行的总预算均以美元计。剩余额度不足单次上限时提前停止。超时或回执异常不自动重试，重跑前请先核对账单。旧版 report.py 命令独立于新版预算控制。

<!-- task-install -->

## 按商品规格整理反馈 · Group feedback by product variant

[查看技能说明 · Review instructions](https://github.com/onefeedapi/skills/tree/main/rednote-review-variants)

```sh
npx skills add onefeedapi/skills --skill rednote-review-variants
```

只用本地样本。两条明确提到大号漏水，一条没写规格。列出大号两条、未知一条，不推算商品缺陷率。

Two comments mention leaks for the large variant. A third gives no size. Keep the third unclassified. These comments cannot establish a defect rate.

<!-- /task-install -->

## 小红书一级评论导出 · Export a single thread

已有笔记链接时可跳过搜索。先把 `--max-pages` 设为 1，检查 CSV 的编码和脱敏效果，再确定是否扩大范围。自己写客户端时，保留原笔记和排序条件，用返回的下一页游标继续。游标为空或重复就停止。

Replace the placeholder with a public note ID. Keep the same note and sort order between pages. Stop on a missing or repeated cursor. Count top-level comments separately from replies.

API 参数示例 · Example parameters for `xiaohongshu.notes.comments.list`

```json
{
  "url": "https://www.xiaohongshu.com/explore/<NOTE_ID>"
}
```

[操作说明 · Guide](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=readme)

## Xiaohongshu comments to CSV

小红书评论导出。输入保存的评论页，按评论编号去重，省略作者字段，初步遮盖邮箱和中国大陆手机号。自由文本仍可能包含隐私，分享前请人工复核。 Export comment text and engagement with basic contact masking. Review free text before sharing.

## Offline demo · 离线运行

Python 3.9+ with the standard library. Uses synthetic records by default. No API key or network access.

```sh
python3 -m unittest
python3 report.py --out demo.csv
```

## 导出小红书评论到 Excel · Verify a two-page CSV export

[Python 和 n8n 导出教程](https://onefeedapi.github.io/agent-integrations/comment-audit/) · [Interactive example](https://onefeedapi.github.io/agent-integrations/comment-audit/#en)

下载示例里的 [pages.json](https://onefeedapi.github.io/agent-integrations/comment-audit/pages.json)，放在 report.py 旁边。这个文件用数组保存两页虚构数据，下面的命令可直接核验，不会写入文件。

```sh
python3 - <<'PYTHON'
import json
from pathlib import Path
from report import read_page, report

pages = json.loads(Path('pages.json').read_text(encoding='utf-8'))
rows = [read_page(page) for page in pages]
ids = [row['id'] for row in report(rows)]
print(sum(map(len, rows)), len(ids), ids)
PYTHON
```

Expect 8 input rows and 6 IDs, 101 through 106. IDs 101 and 102 occur on both pages. A check that compares only the last ID on page one with the first ID on page two misses both overlaps. Use the full ID set for the same note. The CSV exporter keeps rows without IDs, while the interactive audit sets them aside for review.

## Saved responses · 使用已有响应

Save each successful API JSON response as a separate UTF-8 file containing data.items. Keep private data outside version control. Existing output files are never overwritten.

```sh
python3 report.py private/page1.json private/page2.json --out result.csv
```

[OneFeedAPI Console](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&capability=xiaohongshu.notes.comments.list) · [xiaohongshu.notes.comments.list](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export)

脚本不发起请求。获取新数据可能按页计费，请先核对[价格](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export)。

**[小红书评论 CSV 核对](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=field_note)**

导入表格时把评论编号设为文本，按编号查重。一级评论的回复数只是一项统计，不能算作已导出的回复正文。

Count distinct top-level IDs and report nested reply counts separately.
