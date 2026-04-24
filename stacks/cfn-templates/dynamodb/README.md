# DynamoDB CloudFormation Template

## Overview
Production-ready DynamoDB table with auto-scaling, encryption, streams, and backups.

## Features
- On-demand or provisioned billing
- Auto-scaling for provisioned mode
- KMS encryption
- Point-in-time recovery
- DynamoDB Streams
- TTL support
- Global secondary indexes
- CloudWatch alarms

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| TableName | Table name | MyTable |
| BillingMode | Billing mode | PAY_PER_REQUEST |
| ReadCapacityUnits | Read capacity | 5 |
| WriteCapacityUnits | Write capacity | 5 |
| EnablePointInTimeRecovery | Enable PITR | true |
| EnableStreams | Enable streams | true |
| StreamViewType | Stream view type | NEW_AND_OLD_IMAGES |
| TTLEnabled | Enable TTL | true |
| TTLAttributeName | TTL attribute | ttl |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Outputs
- TableName: Table name
- TableArn: Table ARN
- StreamArn: Stream ARN

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-dynamodb-stack \
  --template-body file://dynamodb.yaml \
  --parameters \
    ParameterKey=TableName,ParameterValue=MyTable \
    ParameterKey=BillingMode,ParameterValue=PAY_PER_REQUEST
```

## Usage Examples
Put item:
```bash
aws dynamodb put-item \
  --table-name MyTable-production \
  --item '{"id":{"S":"123"},"timestamp":{"N":"1234567890"},"data":{"S":"value"}}'
```

Query:
```bash
aws dynamodb query \
  --table-name MyTable-production \
  --key-condition-expression "id = :id" \
  --expression-attribute-values '{":id":{"S":"123"}}'
```

## Best Practices
- Use on-demand for unpredictable workloads
- Enable point-in-time recovery
- Use streams for event-driven architectures
- Implement TTL for automatic cleanup
- Monitor throttle events
