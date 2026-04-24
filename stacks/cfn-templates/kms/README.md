# KMS CloudFormation Template

## Overview
Production-ready KMS keys for different use cases with automatic rotation and service-specific policies.

## Features
- Multiple KMS keys for different purposes
- Automatic key rotation enabled
- Service-specific key policies
- Key aliases for easy reference
- Grant support for AWS services
- Key administrator permissions

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| EnableKeyRotation | Enable automatic rotation | true |
| KeyAdministratorArn | Key admin IAM ARN | - |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## KMS Keys Created
1. General Purpose Key: For general encryption needs
2. Database Key: For RDS encryption
3. Storage Key: For S3 and EBS encryption
4. Secrets Key: For Secrets Manager encryption

## Outputs
- GeneralPurposeKeyId: General key ID
- GeneralPurposeKeyArn: General key ARN
- DatabaseKeyId: Database key ID
- StorageKeyId: Storage key ID
- SecretsKeyId: Secrets key ID

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-kms-stack \
  --template-body file://kms.yaml \
  --parameters \
    ParameterKey=KeyAdministratorArn,ParameterValue=arn:aws:iam::123456789012:role/KeyAdmin
```

## Key Aliases
- alias/MyProject/production/general
- alias/MyProject/production/database
- alias/MyProject/production/storage
- alias/MyProject/production/secrets

## Using KMS Keys
Encrypt data:
```bash
aws kms encrypt \
  --key-id alias/MyProject/production/general \
  --plaintext "sensitive data" \
  --output text \
  --query CiphertextBlob
```

Decrypt data:
```bash
aws kms decrypt \
  --ciphertext-blob fileb://encrypted.dat \
  --output text \
  --query Plaintext | base64 --decode
```

## RDS Integration
```yaml
StorageEncrypted: true
KmsKeyId: !Ref DatabaseKey
```

## S3 Integration
```yaml
BucketEncryption:
  ServerSideEncryptionConfiguration:
    - ServerSideEncryptionByDefault:
        SSEAlgorithm: 'aws:kms'
        KMSMasterKeyID: !Ref StorageKey
```

## EBS Integration
```yaml
Encrypted: true
KmsKeyId: !Ref StorageKey
```

## Secrets Manager Integration
```yaml
KmsKeyId: !Ref SecretsKey
```

## Key Rotation
- Automatic rotation enabled (yearly)
- Old key material retained for decryption
- No application changes required
- Rotation history available in CloudTrail

## Key Policies
- Root account has full access
- Service principals have specific permissions
- Grant creation allowed for AWS resources
- Key administrators can manage keys

## Monitoring
CloudTrail logs all KMS API calls:
```bash
aws cloudtrail lookup-events \
  --lookup-attributes AttributeKey=ResourceType,AttributeValue=AWS::KMS::Key
```

## Best Practices
- Use separate keys for different purposes
- Enable automatic rotation
- Use key aliases instead of key IDs
- Implement least privilege access
- Monitor key usage with CloudTrail
- Use grants for temporary access
- Regularly audit key policies
- Enable key deletion protection

## Cost
- $1/month per customer-managed key
- $0.03 per 10,000 requests
- Free tier: 20,000 requests/month
