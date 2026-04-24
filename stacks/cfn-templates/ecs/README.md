# ECS CloudFormation Template

## Overview
Production-ready ECS cluster with Fargate, auto-scaling, and Container Insights.

## Features
- ECS cluster with Fargate and Fargate Spot
- Auto-scaling based on CPU utilization
- Container Insights enabled
- CloudWatch Logs integration
- Deployment circuit breaker
- Private subnet deployment
- IAM roles for tasks

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| VPCStackName | VPC stack name | - |
| ClusterName | ECS cluster name | my-ecs-cluster |
| ServiceName | Service name | my-service |
| ContainerImage | Container image | nginx:latest |
| ContainerPort | Container port | 80 |
| TaskCPU | Task CPU units | 256 |
| TaskMemory | Task memory (MB) | 512 |
| DesiredCount | Desired task count | 2 |
| MinCapacity | Minimum tasks | 1 |
| MaxCapacity | Maximum tasks | 6 |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Outputs
- ClusterName: ECS cluster name
- ServiceName: ECS service name
- TaskSecurityGroupId: Security group ID

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-ecs-stack \
  --template-body file://ecs.yaml \
  --capabilities CAPABILITY_IAM \
  --parameters \
    ParameterKey=VPCStackName,ParameterValue=my-vpc-stack \
    ParameterKey=ContainerImage,ParameterValue=123456789012.dkr.ecr.us-east-1.amazonaws.com/my-app:latest
```

## Auto Scaling
- Scales based on CPU utilization (target: 70%)
- Scale out cooldown: 60 seconds
- Scale in cooldown: 300 seconds
- Min: 1 task, Max: 6 tasks

## Deployment Strategy
- Rolling update with circuit breaker
- Maximum 200% capacity during deployment
- Minimum 100% healthy tasks
- Automatic rollback on failure

## Monitoring
- Container Insights for metrics
- CloudWatch Logs for application logs
- Log retention: 7 days

## Cost Optimization
- 50/50 split between Fargate and Fargate Spot
- Auto-scaling reduces costs during low traffic
