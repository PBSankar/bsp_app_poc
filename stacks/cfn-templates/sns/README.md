# SNS CloudFormation Template

## Overview
Production-ready SNS topics with email subscriptions, encryption, and topic policies.

## Features
- Multiple SNS topics for different purposes
- Email subscriptions
- KMS encryption support
- Topic policies for AWS services
- Dead letter queue for failed deliveries
- CloudWatch and EventBridge integration

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| AlarmEmail | Email for alarms | - |
| NotificationEmail | Email for notifications | - |
| EnableEncryption | Enable KMS encryption | true |
| KMSKeyId | KMS key ID | - |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Topics Created
1. Alarm Topic: For CloudWatch alarms
2. Notification Topic: For general notifications
3. Event Topic: For application events

## Outputs
- AlarmTopicArn: Alarm topic ARN
- NotificationTopicArn: Notification topic ARN
- EventTopicArn: Event topic ARN
- DeadLetterQueueArn: DLQ ARN

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-sns-stack \
  --template-body file://sns.yaml \
  --parameters \
    ParameterKey=AlarmEmail,ParameterValue=alarms@example.com \
    ParameterKey=NotificationEmail,ParameterValue=notifications@example.com \
    ParameterKey=KMSKeyId,ParameterValue=12345678-1234-1234-1234-123456789012
```

## Post-Deployment
Confirm email subscriptions by clicking links in confirmation emails.

## Publishing Messages
AWS CLI:
```bash
aws sns publish \
  --topic-arn arn:aws:sns:region:account:MyProject-production-notifications \
  --message "Hello from SNS" \
  --subject "Test Message"
```

Python:
```python
import boto3

sns = boto3.client('sns')
response = sns.publish(
    TopicArn='arn:aws:sns:region:account:topic-name',
    Message='Hello from SNS',
    Subject='Test Message'
)
```

## Adding Subscriptions
Email:
```bash
aws sns subscribe \
  --topic-arn arn:aws:sns:region:account:topic-name \
  --protocol email \
  --notification-endpoint user@example.com
```

SMS:
```bash
aws sns subscribe \
  --topic-arn arn:aws:sns:region:account:topic-name \
  --protocol sms \
  --notification-endpoint +1234567890
```

Lambda:
```bash
aws sns subscribe \
  --topic-arn arn:aws:sns:region:account:topic-name \
  --protocol lambda \
  --notification-endpoint arn:aws:lambda:region:account:function:name
```

## Message Filtering
Add filter policy to subscription:
```json
{
  "eventType": ["order_placed", "order_cancelled"],
  "price": [{"numeric": [">=", 100]}]
}
```

## CloudWatch Integration
SNS topics automatically work with CloudWatch alarms via topic policy.

## EventBridge Integration
```yaml
EventRule:
  Type: AWS::Events::Rule
  Properties:
    EventPattern:
      source: [aws.ec2]
      detail-type: [EC2 Instance State-change Notification]
    Targets:
      - Arn: !Ref EventTopic
        Id: SNSTarget
```

## S3 Integration
```yaml
NotificationConfiguration:
  TopicConfigurations:
    - Event: s3:ObjectCreated:*
      Topic: !Ref EventTopic
```

## Message Attributes
```bash
aws sns publish \
  --topic-arn arn:aws:sns:region:account:topic \
  --message "Message" \
  --message-attributes '{"key":{"DataType":"String","StringValue":"value"}}'
```

## Dead Letter Queue
Failed message deliveries are sent to DLQ for analysis.

## Monitoring
CloudWatch metrics:
- NumberOfMessagesPublished
- NumberOfNotificationsDelivered
- NumberOfNotificationsFailed

## Best Practices
- Use separate topics for different purposes
- Enable encryption for sensitive data
- Implement message filtering
- Use dead letter queues
- Monitor delivery failures
- Set appropriate retry policies
- Use message attributes for routing
- Implement idempotency in subscribers

## Cost
- $0.50 per million requests
- $0.06 per 100,000 HTTP/S notifications
- $2.00 per 100,000 email notifications
- SMS pricing varies by destination
