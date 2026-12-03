import datetime
import os
import unittest
from unittest.mock import Mock, patch

from botocore.exceptions import ClientError

os.environ.setdefault("SENDER_EMAIL", "sender@example.com")
os.environ.setdefault("RECIPIENT_EMAIL", "recipient@example.com")
os.environ.setdefault("DIGEST_TABLE_NAME", "weekly-digest-entries")

import lambda_function


class GmailBackupStatusTests(unittest.TestCase):
    @patch("lambda_function.boto3.client")
    def test_reports_success_when_all_invocations_succeeded(self, client):
        cloudwatch = Mock()
        client.return_value = cloudwatch
        cloudwatch.get_metric_statistics.side_effect = [
            {"Datapoints": [{"Sum": 4.0}, {"Sum": 3.0}]},
            {"Datapoints": []},
        ]

        status = lambda_function._gmail_backup_status()

        self.assertIn("YES", status)
        self.assertIn("7 successful execution(s)", status)
        self.assertEqual(cloudwatch.get_metric_statistics.call_count, 2)
        calls = cloudwatch.get_metric_statistics.call_args_list
        self.assertEqual([call.kwargs["MetricName"] for call in calls], ["Invocations", "Errors"])
        for call in calls:
            self.assertEqual(call.kwargs["Namespace"], "AWS/Lambda")
            self.assertEqual(call.kwargs["Statistics"], ["Sum"])
            self.assertEqual(call.kwargs["Period"], 3600)
            self.assertEqual(
                call.kwargs["Dimensions"],
                [{"Name": "FunctionName", "Value": "gmail-drive-incremental-backup"}],
            )
            self.assertIsNotNone(call.kwargs["EndTime"].tzinfo)
            self.assertEqual(
                call.kwargs["EndTime"] - call.kwargs["StartTime"],
                datetime.timedelta(days=7),
            )

    @patch("lambda_function.boto3.client")
    def test_warns_when_any_invocation_failed(self, client):
        cloudwatch = Mock()
        client.return_value = cloudwatch
        cloudwatch.get_metric_statistics.side_effect = [
            {"Datapoints": [{"Sum": 7.0}]},
            {"Datapoints": [{"Sum": 1.0}]},
        ]

        status = lambda_function._gmail_backup_status()

        self.assertIn("YES", status)
        self.assertIn("WARNING", status)
        self.assertIn("6 successful execution(s)", status)
        self.assertIn("1 error(s) also occurred", status)
        self.assertIn("7 invocation(s) total", status)

    @patch("lambda_function.boto3.client")
    def test_warns_when_there_were_no_invocations(self, client):
        cloudwatch = Mock()
        client.return_value = cloudwatch
        cloudwatch.get_metric_statistics.side_effect = [
            {"Datapoints": []},
            {"Datapoints": []},
        ]

        status = lambda_function._gmail_backup_status()

        self.assertIn("NO", status)
        self.assertIn("WARNING", status)
        self.assertIn("0 invocation(s), 0 error(s)", status)

    @patch("lambda_function.boto3.client")
    def test_warns_when_metrics_are_unavailable(self, client):
        client.side_effect = ClientError(
            {"Error": {"Code": "AccessDenied", "Message": "denied"}},
            "GetMetricStatistics",
        )

        status = lambda_function._gmail_backup_status()

        self.assertIn("UNKNOWN", status)
        self.assertIn("metrics unavailable", status)


class WeeklyDigestEmailTests(unittest.TestCase):
    def test_yellow_warning_renders_in_html_and_plain_text(self):
        section = "[[green]]computer-backup: SUCCEEDED\n[[yellow]]Snapshot size differs"

        rendered = lambda_function._render_html(section)

        self.assertIn('color:#1a7f37', rendered)
        self.assertIn('color:#9a6700', rendered)
        self.assertNotIn('[[yellow]]', rendered)
        self.assertEqual(
            lambda_function.COLOR_TAG.sub('', section),
            'computer-backup: SUCCEEDED\nSnapshot size differs',
        )

    @patch('lambda_function._gmail_backup_status', return_value='Gmail status')
    @patch('lambda_function._collect_digest_sections', return_value=[])
    @patch('lambda_function._collect_credit_balance', return_value=None)
    @patch('lambda_function.boto3.client')
    def test_email_ends_with_project_name(self, client, credit_balance, sections, gmail_status):
        ce = Mock()
        ce.get_cost_and_usage.return_value = {'ResultsByTime': []}
        ses = Mock()
        client.side_effect = lambda service, **kwargs: ce if service == 'ce' else ses

        lambda_function.lambda_handler({}, None)

        body = ses.send_email.call_args.kwargs['Message']['Body']
        self.assertTrue(body['Text']['Data'].endswith('\nProject: weekly_summary\n'))
        self.assertTrue(body['Html']['Data'].endswith('\nProject: weekly_summary\n</pre>'))


if __name__ == "__main__":
    unittest.main()
