# EFS CloudFormation Template

## Overview
Production-ready EFS file system with encryption, lifecycle management, and automatic backups.

## Features
- Encrypted at rest with KMS
- Mount targets in multiple AZs
- Lifecycle management to IA storage
- Automatic backups with AWS Backup
- Access point for application access
- Enforces encryption in transit
- Security group for NFS access

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| VPCStackName | VPC stack name | - |
| PerformanceMode | Performance mode | generalPurpose |
| ThroughputMode | Throughput mode | bursting |
| ProvisionedThroughput | Provisioned throughput (MiB/s) | 0 |
| LifecyclePolicy | Transition to IA policy | AFTER_30_DAYS |
| EnableBackup | Enable automatic backup | true |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Outputs
- FileSystemId: EFS file system ID
- FileSystemArn: EFS file system ARN
- AccessPointId: Access point ID
- SecurityGroupId: Security group ID

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-efs-stack \
  --template-body file://efs.yaml \
  --parameters \
    ParameterKey=VPCStackName,ParameterValue=my-vpc-stack \
    ParameterKey=PerformanceMode,ParameterValue=generalPurpose
```

## Mounting EFS
On EC2 instance:
```bash
# Install EFS utils
sudo yum install -y amazon-efs-utils

# Mount using file system ID
sudo mount -t efs fs-12345678:/ /mnt/efs

# Mount using access point
sudo mount -t efs -o tls,accesspoint=fsap-12345678 fs-12345678:/ /mnt/efs

# Add to /etc/fstab for automatic mounting
fs-12345678:/ /mnt/efs efs _netdev,tls,accesspoint=fsap-12345678 0 0
```

## ECS/EKS Integration
Use the access point ID in task definitions or persistent volume claims.

## Performance Modes
- generalPurpose: Low latency, up to 7,000 file operations/sec
- maxIO: Higher throughput, slightly higher latency

## Throughput Modes
- bursting: Scales with file system size
- provisioned: Fixed throughput regardless of size
- elastic: Automatically scales throughput

## Lifecycle Management
- Files transition to IA storage after configured period
- Automatic transition back to primary storage on access
- Reduces costs for infrequently accessed data

## Security
- Encryption at rest with customer-managed KMS key
- Encryption in transit enforced by file system policy
- NFS access restricted to VPC CIDR
