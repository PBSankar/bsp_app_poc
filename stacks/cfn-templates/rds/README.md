# RDS CloudFormation Template

## Overview
Production-ready RDS instance with Multi-AZ deployment, encryption, automated backups, and monitoring.

## Features
- Multi-AZ deployment for high availability
- Encrypted storage with KMS
- Automated backups with configurable retention
- Performance Insights enabled
- CloudWatch alarms for CPU and storage
- Custom parameter group
- Deletion protection
- Private subnet deployment

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| VPCStackName | VPC stack name | - |
| DBEngine | Database engine | postgres |
| DBEngineVersion | Engine version | 14.7 |
| DBInstanceClass | Instance class | db.t3.medium |
| DBAllocatedStorage | Storage size (GB) | 100 |
| DBName | Database name | mydb |
| DBUsername | Master username | admin |
| DBPassword | Master password | - |
| MultiAZ | Enable Multi-AZ | true |
| BackupRetentionPeriod | Backup retention (days) | 7 |
| PreferredBackupWindow | Backup window | 03:00-04:00 |
| PreferredMaintenanceWindow | Maintenance window | sun:04:00-sun:05:00 |
| StorageEncrypted | Enable encryption | true |
| EnablePerformanceInsights | Enable Performance Insights | true |
| DeletionProtection | Enable deletion protection | true |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Prerequisites
- VPC stack deployed
- Strong password for DBPassword parameter

## Outputs
- DBInstanceEndpoint: Database endpoint address
- DBInstancePort: Database port
- DBSecurityGroupId: Security group ID

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-rds-stack \
  --template-body file://rds.yaml \
  --parameters \
    ParameterKey=VPCStackName,ParameterValue=my-vpc-stack \
    ParameterKey=DBPassword,ParameterValue=YourStrongPassword123!
```

## Security Best Practices
- Store passwords in AWS Secrets Manager
- Use IAM database authentication when possible
- Enable encryption at rest and in transit
- Regular security patches via maintenance windows
- Monitor CloudWatch logs for suspicious activity

## Backup & Recovery
- Automated daily backups during backup window
- Point-in-time recovery enabled
- Snapshot created on deletion
- 7-day retention (configurable)
