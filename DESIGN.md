# Weekly Summary Email Design

The `weekly-digest-send` Lambda runs on the existing Monday EventBridge schedule. It reads the trailing seven days of AWS cost, the current week's submitted digest sections from DynamoDB, and recent Gmail backup metrics, then sends one SES email. Runtime work and email length grow with the number and length of submitted sections; this change adds no AWS API calls or scheduled runs.

`weekly-digest-send` Lambda 按现有的 EventBridge 周一定时规则运行。它读取过去七天的 AWS 费用、DynamoDB 中当周提交的摘要区块，以及近期 Gmail 备份指标，然后通过 SES 发送一封邮件。运行工作量和邮件长度随提交区块的数量及长度增长；本次更改不增加 AWS API 调用或定时运行次数。

Contributors may prefix lines with `[[green]]`, `[[yellow]]`, or `[[red]]`. The text email removes these markers; the HTML email renders their lines with the corresponding color. The last line of both email bodies is `Project: weekly_summary`. The renderer escapes contributor text before inserting it into HTML.

提交端可在行首使用 `[[green]]`、`[[yellow]]` 或 `[[red]]`。纯文本邮件移除这些标记；HTML 邮件用相应颜色显示标记行。两种邮件正文的最后一行都是 `Project: weekly_summary`。渲染器在将提交文本插入 HTML 前先进行转义。
