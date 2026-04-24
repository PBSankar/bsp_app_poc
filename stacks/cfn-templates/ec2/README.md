# EC2 CloudFormation Template

## Overview
Production-ready EC2 Auto Scaling Group with launch template, security groups, IAM roles, and CloudWatch alarms.

## Features
- Auto Scaling Group with configurable min/max/desired capacity
- Launch Template with encrypted EBS volumes
- IAM role with SSM and CloudWatch permissions
- CPU-based auto-scaling policies
- CloudWatch alarms for scaling triggers
- Security group with HTTP/HTTPS access

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| VPCStackName | VPC stack name for imports | - |
| InstanceType | EC2 instance type | t3.medium |
| AMIId | AMI ID (uses latest Amazon Linux 2) | Latest AL2 |
| KeyName | EC2 key pair name | - |
| MinSize | Minimum instances | 1 |
| MaxSize | Maximum instances | 4 |
| DesiredCapacity | Desired instances | 2 |
| VolumeSize | EBS volume size (GB) | 30 |
| VolumeType | EBS volume type | gp3 |
| EnableDetailedMonitoring | Enable detailed monitoring | true |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Prerequisites
- VPC stack must be deployed first
- EC2 key pair must exist

## Outputs
- AutoScalingGroupName: ASG name
- SecurityGroupId: Security group ID
- InstanceRoleArn: IAM role ARN

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-ec2-stack \
  --template-body file://ec2.yaml \
  --capabilities CAPABILITY_IAM \
  --parameters \
    ParameterKey=VPCStackName,ParameterValue=my-vpc-stack \
    ParameterKey=KeyName,ParameterValue=my-key-pair \
    ParameterKey=Environment,ParameterValue=production
```

## Auto Scaling
- Scales up when CPU > 70% for 10 minutes
- Scales down when CPU < 30% for 10 minutes
- 60-second cooldown between scaling actions
