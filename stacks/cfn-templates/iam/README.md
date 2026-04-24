# IAM CloudFormation Template

## Overview
Production-ready IAM roles, policies, groups, and password policy for secure access management.

## Features
- IAM groups (Developers, Admins)
- IAM roles (ReadOnly, PowerUser, Application)
- Custom managed policies (S3, DynamoDB, Secrets Manager)
- Instance profile for EC2
- Strong password policy
- Least privilege access patterns

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Outputs
- DevelopersGroupName: Developers group name
- AdminsGroupName: Admins group name
- ApplicationRoleArn: Application role ARN
- InstanceProfileArn: Instance profile ARN
- ReadOnlyRoleArn: Read-only role ARN

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-iam-stack \
  --template-body file://iam.yaml \
  --capabilities CAPABILITY_NAMED_IAM \
  --parameters \
    ParameterKey=ProjectName,ParameterValue=MyProject
```

## IAM Groups
- Developers: Read-only access to all AWS resources
- Admins: Full administrator access

## IAM Roles
- ReadOnlyRole: Cross-account read-only access
- PowerUserRole: PowerUser access (no IAM)
- ApplicationRole: Application-specific permissions

## Custom Policies
- S3AccessPolicy: Read/write to project S3 buckets
- DynamoDBAccessPolicy: CRUD operations on project tables
- SecretsManagerAccessPolicy: Read secrets for the project

## Password Policy
- Minimum length: 14 characters
- Requires: symbols, numbers, uppercase, lowercase
- Password expiration: 90 days
- Password reuse prevention: 5 passwords
- Users can change their own passwords

## Adding Users to Groups
```bash
aws iam add-user-to-group \
  --user-name john.doe \
  --group-name MyProject-production-developers
```

## Assuming Roles
```bash
aws sts assume-role \
  --role-arn arn:aws:iam::ACCOUNT_ID:role/MyProject-production-readonly-role \
  --role-session-name my-session \
  --external-id MyProject-readonly
```

## Best Practices
- Use groups to assign permissions to users
- Use roles for applications and services
- Follow least privilege principle
- Enable MFA for privileged accounts
- Rotate credentials regularly
- Use IAM Access Analyzer
- Enable CloudTrail for audit logging

## Attaching to Resources
EC2 instance:
```yaml
IamInstanceProfile: !Ref InstanceProfile
```

Lambda function:
```yaml
Role: !GetAtt ApplicationRole.Arn
```

ECS task:
```yaml
TaskRoleArn: !GetAtt ApplicationRole.Arn
```
