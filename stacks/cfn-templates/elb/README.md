# Application Load Balancer CloudFormation Template

## Overview
Production-ready Application Load Balancer with HTTPS, health checks, access logging, and CloudWatch alarms.

## Features
- Internet-facing ALB in public subnets
- HTTPS with ACM certificate
- HTTP to HTTPS redirect
- Health checks with configurable parameters
- Access logging to S3
- Session stickiness
- CloudWatch alarms for monitoring
- Deletion protection
- HTTP/2 enabled
- TLS 1.2 minimum

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| VPCStackName | VPC stack name | - |
| CertificateArn | ACM certificate ARN | - |
| HealthCheckPath | Health check path | /health |
| HealthCheckInterval | Health check interval (sec) | 30 |
| HealthCheckTimeout | Health check timeout (sec) | 5 |
| HealthyThresholdCount | Healthy threshold | 2 |
| UnhealthyThresholdCount | Unhealthy threshold | 3 |
| EnableAccessLogs | Enable access logs | true |
| AccessLogsBucket | S3 bucket for logs | - |
| EnableDeletionProtection | Enable deletion protection | true |
| IdleTimeout | Idle timeout (sec) | 60 |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

> Numeric health check and idle timeout parameters include range validation.

## Prerequisites
- VPC stack deployed
- ACM certificate created
- S3 bucket for access logs with proper bucket policy

## Outputs
- LoadBalancerDNS: ALB DNS name
- LoadBalancerArn: ALB ARN
- TargetGroupArn: Target group ARN
- SecurityGroupId: Security group ID

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-alb-stack \
  --template-body file://elb.yaml \
  --parameters \
    ParameterKey=VPCStackName,ParameterValue=my-vpc-stack \
    ParameterKey=CertificateArn,ParameterValue=arn:aws:acm:region:account:certificate/id \
    ParameterKey=AccessLogsBucket,ParameterValue=my-logs-bucket
```

## S3 Bucket Policy for Access Logs
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": {
      "AWS": "arn:aws:iam::ELB-ACCOUNT-ID:root"
    },
    "Action": "s3:PutObject",
    "Resource": "arn:aws:s3:::bucket-name/alb-logs/*"
  }]
}
```

## Monitoring
- UnHealthyHostCount alarm triggers when unhealthy hosts > 1
- TargetResponseTime alarm triggers when response time > 1 second
