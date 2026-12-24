# 小红书评论批量导出 CSV 与 JSON

[English](README.en.md) · [OneFeedAPI](README.md)

有笔记链接可直接导出一级评论。只有关键词时先搜索，再按编号选择一篇，搜索与评论分页分别计费。样例的 c1 重复出现，导出后只保留第一条。分享表格前复核正文里的个人信息。

<!-- task-install -->

## 按商品规格整理反馈

[查看技能说明](https://github.com/onefeedapi/skills/tree/main/rednote-review-variants)

```sh
npx skills add onefeedapi/skills --skill rednote-review-variants
```

只用本地样本。两条明确提到大号漏水，一条没写规格。列出大号两条、未知一条，不推算商品缺陷率。

<!-- /task-install -->

## 示例与结果核对

在仓库根目录运行。
```sh
python3 export.py --demo --out demo-comments
```
以下是 [样例输入](sample.json) 中的第一条记录。
```json
{
  "id": "c1",
  "text": "请问多少钱？",
  "metrics": {
    "likes": 5
  }
}
```
先查看输出目录中的 rows.csv。更换目录名后再运行，避免覆盖已有文件。

## 相关接口与参数

- [小红书笔记搜索](https://onefeedapi.com/zh/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=reference_zh)
- [小红书笔记评论](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=guide_zh&capability=xiaohongshu.notes.comments.list) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=xiaohongshu-comment-export&utm_content=guide_zh)
