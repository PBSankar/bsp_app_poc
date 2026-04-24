# Lambda CloudFormation Template

## Overview
Production-ready Lambda function with versioning, aliases, monitoring, and error handling.

## Features
- Lambda function with configurable runtime
- Versioning and aliases
- Reserved concurrency
- X-Ray tracing
- CloudWatch Logs with retention
- CloudWatch alarms (errors, throttles, duration)
- Event invoke configuration with retries
- IAM execution role

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| FunctionName | Function name | my-lambda-function |
| Runtime | Runtime environment | python3.11 |
| MemorySize | Memory allocation (MB) | 256 |
| Timeout | Timeout (seconds) | 30 |
| ReservedConcurrentExecutions | Reserved concurrency | 10 |
| EnableXRayTracing | Enable X-Ray tracing | true |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Outputs
- FunctionArn: Lambda function ARN
- FunctionName: Lambda function name
- AliasArn: Lambda alias ARN
- RoleArn: Execution role ARN

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-lambda-stack \
  --template-body file://lambda.yaml \
  --capabilities CAPABILITY_IAM \
  --parameters \
    ParameterKey=FunctionName,ParameterValue=my-function \
    ParameterKey=Runtime,ParameterValue=python3.11
```

## Updating Function Code
Replace inline code with S3 deployment:
```yaml
Code:
  S3Bucket: my-deployment-bucket
  S3Key: lambda/my-function.zip
```

Or use AWS CLI:
```bash
aws lambda update-function-code \
  --function-name my-lambda-function-production \
  --s3-bucket my-deployment-bucket \
  --s3-key lambda/my-function.zip
```

## Monitoring
- Error alarm: Triggers when errors > 5 in 5 minutes
- Throttle alarm: Triggers on any throttles
- Duration alarm: Triggers when duration approaches timeout
- CloudWatch Logs for debugging
- X-Ray for distributed tracing

## Event Invoke Configuration
- Maximum retry attempts: 2
- Maximum event age: 1 hour
- Failed events can be sent to DLQ (add SQS queue)

## Best Practices
- Use environment variables for configuration
- Implement proper error handling
- Use Lambda Layers for dependencies
- Enable X-Ray for production debugging
- Set appropriate memory and timeout
- Use reserved concurrency to control costs
- Implement dead letter queues for failed events

## Adding Triggers
API Gateway:
```yaml
ApiGatewayInvokePermission:
  Type: AWS::Lambda::Permission
  Properties:
    FunctionName: !Ref LambdaFunction
    Action: lambda:InvokeFunction
    Principal: apigateway.amazonaws.com
```

S3:
```yaml
S3InvokePermission:
  Type: AWS::Lambda::Permission
  Properties:
    FunctionName: !Ref LambdaFunction
    Action: lambda:InvokeFunction
    Principal: s3.amazonaws.com
    SourceArn: !Sub 'arn:aws:s3:::bucket-name'
```
