# Export Xiaohongshu (RedNote) comments to CSV and JSON

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

Start with a note link for top-level comments. If you only have a keyword, search first and select one result. Search and comment pages are billed separately. The sample keeps the first occurrence of c1. Review free text before sharing the CSV.

<!-- task-install -->

## Group feedback by product variant

[Review instructions](https://github.com/onefeedapi/skills/tree/main/rednote-review-variants)

```sh
npx skills add onefeedapi/skills --skill rednote-review-variants
```

Two comments mention leaks for the large variant. A third gives no size. Keep the third unclassified. These comments cannot establish a defect rate.

<!-- /task-install -->

## Try the example and check the result

Run from the repository root.
```sh
python3 export.py --demo --out demo-comments
```
First record from the [input fixture](sample.json).
```json
{
  "id": "c1",
  "text": "请问多少钱？",
  "metrics": {
    "likes": 5
  }
}
```
Open rows.csv in the output directory. Choose a new folder for each run.

## Endpoint reference

- [Xiaohongshu note search](https://onefeedapi.com/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=reference_en)
- [Xiaohongshu note comments](https://onefeedapi.com/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=guide_en&capability=xiaohongshu.notes.comments.list) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=guide_en)
