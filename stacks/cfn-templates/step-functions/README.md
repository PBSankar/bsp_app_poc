# Step Functions CloudFormation Template

## Overview
Production-ready Step Functions state machine with error handling, retries, and logging.

## Features
- Standard or Express workflows
- Error handling and retries
- CloudWatch Logs integration
- X-Ray tracing
- IAM role with permissions
- CloudWatch alarms
- Sample workflow definition

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| StateMachineName | State machine name | MyStateMachine |
| StateMachineType | Type (STANDARD/EXPRESS) | STANDARD |
| LogLevel | Log level | ALL |
| TracingEnabled | Enable X-Ray tracing | true |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Outputs
- StateMachineArn: State machine ARN
- StateMachineName: State machine name
- RoleArn: Execution role ARN

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-stepfunctions-stack \
  --template-body file://step-functions.yaml \
  --capabilities CAPABILITY_IAM \
  --parameters \
    ParameterKey=StateMachineName,ParameterValue=MyWorkflow
```

## Starting Execution
```bash
aws stepfunctions start-execution \
  --state-machine-arn arn:aws:states:region:account:stateMachine:name \
  --input '{"key":"value"}'
```

## Workflow Pattern
The template includes:
- Task state with Lambda invocation
- Error handling with Catch
- Retry logic with exponential backoff
- Choice state for branching
- SNS notification on error
- Success and Fail states

## Best Practices
- Use Express for high-volume workloads
- Implement error handling
- Add retry logic
- Enable X-Ray tracing
- Monitor execution metrics
