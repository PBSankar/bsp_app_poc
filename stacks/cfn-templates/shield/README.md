# AWS Shield CloudFormation Template

## Overview

Production-ready AWS Shield Advanced protection with DRT access and DDoS monitoring.

## Features

- Shield Advanced protection
- DRT (DDoS Response Team) access
- Emergency contact configuration (email + SMS)
- S3 bucket for DRT logs (auto-generated bucket name)
- CloudWatch alarms for DDoS
- SNS notifications
- Automated response

## Parameters

|Parameter|Description|Default|
|---|---|---|
|Environment|Environment name|production|
|ProtectionName|Protection name|MyProtection|
|ResourceArn|Resource ARN to protect|-|
|EmergencyContactEmail|Emergency email|-|
|EmergencyContactPhone|Emergency phone (SMS subscription)|-|
|ProjectName|Project name|MyProject|
|Owner|Owner tag|DevOps|

## Outputs

- ProtectionId: Shield protection ID
- DRTRoleArn: DRT access role ARN
- DRTLogBucket: Log bucket name
- SNSTopicArn: SNS topic ARN

## Deployment

```bash
aws cloudformation create-stack \
  --stack-name my-shield-stack \
  --template-body file://shield.yaml \
  --capabilities CAPABILITY_NAMED_IAM \
  --parameters \
    ParameterKey=ResourceArn,ParameterValue=arn:aws:elasticloadbalancing:... \
    ParameterKey=EmergencyContactEmail,ParameterValue=security@example.com \
    ParameterKey=EmergencyContactPhone,ParameterValue=+1234567890
```

## Prerequisites

- AWS Shield Advanced subscription ($3,000/month)
- Resources to protect (ALB, CloudFront, Route53, EIP)

## Protected Resources

Shield Advanced can protect:

- Elastic Load Balancers (ALB, NLB, CLB)
- CloudFront distributions
- Route53 hosted zones
- Elastic IP addresses
- Global Accelerator

## DRT Access

The DRT can:

- Analyze attack patterns
- Create WAF rules
- Modify Route53 records
- Access CloudWatch metrics
- Review flow logs

## Cost Shield

Shield Advanced includes:

- DDoS cost protection
- No charges for scaling during attacks
- WAF at no additional cost
- 24/7 DRT support

## Monitoring

CloudWatch metrics:

- DDoSDetected
- DDoSAttackBitsPerSecond
- DDoSAttackPacketsPerSecond
- DDoSAttackRequestsPerSecond

## Best Practices

- Enable for critical resources
- Configure emergency contacts
- Grant DRT access
- Enable CloudWatch alarms
- Regular attack simulations
- Document response procedures
- Integrate with WAF

## Emergency Response

1. Automatic detection and mitigation
2. SNS notification sent
3. DRT can be engaged
4. Review attack metrics
5. Post-incident analysis

## Cost

- $3,000/month subscription
- Data transfer out charges waived during attacks
- No additional charges for protected resources
