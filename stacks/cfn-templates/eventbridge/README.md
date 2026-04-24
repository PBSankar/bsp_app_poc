# EventBridge CloudFormation Template

## Overview
Production-ready EventBridge setup with custom event bus, rules, and targets.

## Features
- Custom event bus (optional)
- Multiple event rules
- CloudWatch Logs target
- Dead letter queue
- Scheduled events
- Event pattern matching
- CloudWatch alarms

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| EventBusName | Custom event bus name | custom-event-bus |
| CreateCustomBus | Create custom bus | false |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Outputs
- EventBusArn: Event bus ARN
- EC2StateChangeRuleArn: EC2 rule ARN
- ScheduledRuleArn: Scheduled rule ARN
- DeadLetterQueueArn: DLQ ARN

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-eventbridge-stack \
  --template-body file://eventbridge.yaml \
  --capabilities CAPABILITY_IAM \
  --parameters \
    ParameterKey=CreateCustomBus,ParameterValue=true
```

## Sending Events
```bash
aws events put-events \
  --entries '[{
    "Source": "custom.application",
    "DetailType": "order.placed",
    "Detail": "{\"orderId\":\"123\",\"amount\":100}"
  }]'
```

## Rules Included
1. EC2 State Change: Monitors instance state
2. Scheduled Task: Runs every 5 minutes
3. Custom Events: Application-specific events

## Best Practices
- Use custom event buses for organization
- Implement dead letter queues
- Monitor failed invocations
- Use event patterns efficiently
- Archive events for compliance
