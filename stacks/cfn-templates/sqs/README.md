# SQS CloudFormation Template

## Overview
Production-ready SQS queues with dead letter queues, encryption, and monitoring.

## Features
- Standard queue for high throughput
- FIFO queue for ordering and deduplication
- High-throughput FIFO queue
- Dead letter queues for failed messages
- KMS encryption support
- Queue policies for SNS integration
- CloudWatch alarms for monitoring
- Content-based deduplication

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| EnableEncryption | Enable KMS encryption | true |
| KMSKeyId | KMS key ID | - |
| MessageRetentionPeriod | Retention (seconds) | 345600 (4 days) |
| VisibilityTimeout | Visibility timeout (sec) | 30 |
| MaxReceiveCount | Max receives before DLQ | 3 |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Queues Created
1. Standard Queue: High throughput, at-least-once delivery
2. FIFO Queue: Ordered, exactly-once delivery
3. High-Throughput FIFO: Per-message-group ordering
4. Dead Letter Queues: For failed messages

## Outputs
- StandardQueueUrl: Standard queue URL
- StandardQueueArn: Standard queue ARN
- FifoQueueUrl: FIFO queue URL
- FifoQueueArn: FIFO queue ARN
- HighThroughputFifoQueueUrl: High throughput queue URL

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-sqs-stack \
  --template-body file://sqs.yaml \
  --parameters \
    ParameterKey=KMSKeyId,ParameterValue=12345678-1234-1234-1234-123456789012
```

## Sending Messages
Standard queue:
```bash
aws sqs send-message \
  --queue-url https://sqs.region.amazonaws.com/account/queue-name \
  --message-body "Hello from SQS"
```

FIFO queue:
```bash
aws sqs send-message \
  --queue-url https://sqs.region.amazonaws.com/account/queue-name.fifo \
  --message-body "Hello from FIFO" \
  --message-group-id "group1" \
  --message-deduplication-id "unique-id-123"
```

Python:
```python
import boto3

sqs = boto3.client('sqs')
response = sqs.send_message(
    QueueUrl='https://sqs.region.amazonaws.com/account/queue',
    MessageBody='Hello from SQS',
    MessageAttributes={
        'Author': {'StringValue': 'John', 'DataType': 'String'}
    }
)
```

## Receiving Messages
```bash
aws sqs receive-message \
  --queue-url https://sqs.region.amazonaws.com/account/queue \
  --max-number-of-messages 10 \
  --wait-time-seconds 20
```

Python:
```python
messages = sqs.receive_message(
    QueueUrl='queue-url',
    MaxNumberOfMessages=10,
    WaitTimeSeconds=20,
    MessageAttributeNames=['All']
)

for message in messages.get('Messages', []):
    # Process message
    print(message['Body'])
    
    # Delete message
    sqs.delete_message(
        QueueUrl='queue-url',
        ReceiptHandle=message['ReceiptHandle']
    )
```

## Lambda Integration
```yaml
EventSourceMapping:
  Type: AWS::Lambda::EventSourceMapping
  Properties:
    EventSourceArn: !GetAtt StandardQueue.Arn
    FunctionName: !Ref MyLambdaFunction
    BatchSize: 10
```

## SNS to SQS
Queue policy allows SNS to publish messages.

## Queue Types Comparison
Standard:
- Unlimited throughput
- At-least-once delivery
- Best-effort ordering

FIFO:
- 300 TPS (3000 with batching)
- Exactly-once delivery
- Strict ordering

High-Throughput FIFO:
- 3000 TPS per message group
- Exactly-once per group
- Ordering per group

## Dead Letter Queues
Messages move to DLQ after MaxReceiveCount failures. Analyze DLQ messages to fix processing issues.

## Monitoring
CloudWatch metrics:
- ApproximateNumberOfMessagesVisible
- ApproximateAgeOfOldestMessage
- NumberOfMessagesSent
- NumberOfMessagesReceived
- NumberOfMessagesDeleted

Alarms:
- DLQ messages alarm
- Queue depth alarm

## Best Practices
- Use FIFO only when ordering is required
- Set appropriate visibility timeout
- Implement idempotent message processing
- Use dead letter queues
- Enable encryption for sensitive data
- Use long polling (WaitTimeSeconds)
- Batch operations for efficiency
- Monitor queue depth and age
- Implement exponential backoff for retries

## Cost
Standard:
- $0.40 per million requests
- $0.09 per GB data transfer

FIFO:
- $0.50 per million requests
- $0.09 per GB data transfer

Free tier: 1 million requests/month
