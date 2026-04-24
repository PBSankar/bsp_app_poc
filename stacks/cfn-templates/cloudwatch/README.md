# CloudWatch CloudFormation Template

## Overview
Production-ready CloudWatch setup with dashboards, alarms, log groups, metric filters, and SNS notifications.

## Features
- CloudWatch dashboard with key metrics
- Log groups with retention policies
- Metric filters for error tracking
- CloudWatch alarms with SNS notifications
- Composite alarms for complex conditions
- Logs Insights saved queries
- Email notifications for alarms

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| AlarmEmail | Email for notifications | - |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Outputs
- SNSTopicArn: SNS topic ARN
- DashboardURL: Dashboard URL
- ApplicationLogGroupName: App log group name
- ErrorLogGroupName: Error log group name

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-cloudwatch-stack \
  --template-body file://cloudwatch.yaml \
  --parameters \
    ParameterKey=AlarmEmail,ParameterValue=ops@example.com \
    ParameterKey=ProjectName,ParameterValue=MyProject
```

## Post-Deployment
Confirm SNS subscription by clicking the link in the email.

## Dashboard Widgets
- EC2 CPU utilization
- RDS metrics (CPU, connections)
- Lambda metrics (invocations, errors, duration)
- Recent error logs

## Metric Filters
Extracts ERROR level logs and creates custom metric for alarming.

## Alarms
- ErrorAlarm: Triggers when error count > 10 in 5 minutes
- CompositeAlarm: Combines multiple alarm conditions

## Log Groups
- Application logs: 30-day retention
- Error logs: 90-day retention

## Logs Insights Queries
Pre-saved query for error analysis with 5-minute bins.

## Using Logs Insights
```bash
aws logs start-query \
  --log-group-name /aws/MyProject/production/application \
  --start-time $(date -d '1 hour ago' +%s) \
  --end-time $(date +%s) \
  --query-string 'fields @timestamp, @message | filter level = "ERROR"'
```

## Custom Metrics
Publish custom metrics:
```bash
aws cloudwatch put-metric-data \
  --namespace MyProject/production \
  --metric-name CustomMetric \
  --value 1.0 \
  --timestamp $(date -u +%Y-%m-%dT%H:%M:%S)
```

## Alarm Actions
Add additional actions:
- Auto Scaling policies
- Lambda functions
- Systems Manager automation

## Best Practices
- Set appropriate alarm thresholds
- Use composite alarms for complex scenarios
- Implement log retention policies
- Use metric filters for custom metrics
- Create dashboards for different teams
- Enable CloudWatch Container Insights
- Use CloudWatch Logs Insights for analysis
- Set up cross-region dashboards if needed

## Cost Optimization
- Adjust log retention based on compliance
- Use metric filters instead of custom metrics
- Archive old logs to S3
- Use CloudWatch Logs data protection
