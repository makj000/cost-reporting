# 2026-11-30 Weekly Summary Email

The weekly digest email renderer now recognizes a yellow marker for backup-size warnings. The email ends with `Project: weekly_summary` in both plain text and HTML. The backup contributor keeps a successful run green and marks a size difference over 0.1G yellow; failed runs and unknown sizes remain red. Status: local code and tests complete; cloud deployment pending review.

周报邮件渲染器现可识别用于备份大小警告的黄色标记。纯文本和 HTML 邮件都以 `Project: weekly_summary` 结尾。备份提交端将成功运行保持绿色，大小差异超过 0.1G 时标为黄色；运行失败及大小未知时仍为红色。状态：本地代码和测试已完成；云端部署待审查。

Each scheduled Monday run still queries the trailing seven days of AWS cost, reads that week's digest rows, checks seven days of Gmail-backup metrics, and sends one SES email. The number of digest rows determines the query result and email length; the new color and footer add only a few bytes and no AWS API calls. The send schedule remains once per week, about four or five runs per month. Expected incremental monthly cost is effectively zero because call counts are unchanged. Account-specific free allowance and actual cost have not been verified. No permissions or secrets change.

每个周一定时运行仍查询过去七天的 AWS 费用、读取当周的摘要记录、检查过去七天的 Gmail 备份指标，并通过 SES 发送一封邮件。摘要记录数量决定查询结果和邮件长度；新增颜色与页脚仅增加少量字节，不增加 AWS API 调用。发送频率仍为每周一次，每月约四至五次。由于调用次数不变，预计每月增量费用基本为零；账户适用的免费额度和实际费用尚未核实。权限和密钥均未改变。

Deployment completed on December 2, 2026. The live `weekly-digest-send` Lambda is Active with a Successful update status and the expected code hash. A CloudWatch search from November 25 found no matching ERROR, Exception, or timeout events. Cost Explorer showed $0.0023096916 for November 25–30 and $0.000268221 for December 1 across the account's Lambda, DynamoDB, and SES services combined; these figures are not specific to this project. No scheduled run has occurred after deployment, so the resulting email has not yet been observed. Status: deployed; post-deployment configuration and logs verified, next Monday email pending observation.

部署于 2026 年 12 月 2 日完成。线上 `weekly-digest-send` Lambda 状态为 Active，更新状态为 Successful，代码哈希符合预期。查询 11 月 25 日以来的 CloudWatch 日志，未发现匹配 ERROR、Exception 或超时的记录。Cost Explorer 显示账户中 Lambda、DynamoDB 和 SES 服务合计费用：11 月 25 日至 30 日为 $0.0023096916，12 月 1 日为 $0.000268221；这些金额并非本项目独立费用。部署后尚未发生定时运行，因此还没有观察到结果邮件。状态：已部署；已核对部署配置和日志，下周一邮件待观察。
