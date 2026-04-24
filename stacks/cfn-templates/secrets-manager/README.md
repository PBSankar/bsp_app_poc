# Secrets Manager CloudFormation Template

## Overview
Production-ready Secrets Manager setup with KMS encryption and automatic rotation support.

## Features
- Multiple secrets for different purposes
- KMS encryption
- Auto-generated passwords
- Resource policies for protection
- IAM role for rotation Lambda
- Structured JSON secrets
- Deletion protection

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| KMSKeyId | KMS key ID for encryption | - |
| EnableRotation | Enable auto rotation | true |
| RotationDays | Days between rotations | 30 |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Secrets Created
1. Database Credentials: Auto-generated password
2. API Key: External service credentials
3. Application Config: JWT, encryption keys

## Outputs
- DatabaseSecretArn: Database secret ARN
- ApiKeySecretArn: API key secret ARN
- ApplicationSecretArn: Application secret ARN

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-secrets-stack \
  --template-body file://secrets-manager.yaml \
  --capabilities CAPABILITY_IAM \
  --parameters \
    ParameterKey=KMSKeyId,ParameterValue=12345678-1234-1234-1234-123456789012
```

## Post-Deployment
Update placeholder values:
```bash
aws secretsmanager update-secret \
  --secret-id MyProject/production/api/key \
  --secret-string '{"api_key":"real_key","api_secret":"real_secret","endpoint":"https://api.example.com"}'
```

## Retrieving Secrets
AWS CLI:
```bash
aws secretsmanager get-secret-value \
  --secret-id MyProject/production/database/credentials \
  --query SecretString \
  --output text
```

Python:
```python
import boto3
import json

client = boto3.client('secretsmanager')
response = client.get_secret_value(SecretId='MyProject/production/database/credentials')
secret = json.loads(response['SecretString'])
username = secret['username']
password = secret['password']
```

Node.js:
```javascript
const AWS = require('aws-sdk');
const client = new AWS.SecretsManager();

const secret = await client.getSecretValue({
  SecretId: 'MyProject/production/database/credentials'
}).promise();

const credentials = JSON.parse(secret.SecretString);
```

## Rotation Setup
For RDS rotation, use AWS-provided Lambda:
```yaml
RotationSchedule:
  Type: AWS::SecretsManager::RotationSchedule
  Properties:
    SecretId: !Ref DatabaseSecret
    RotationLambdaARN: !GetAtt RotationLambda.Arn
    RotationRules:
      AutomaticallyAfterDays: 30
```

## IAM Permissions
Grant access to applications:
```yaml
- Effect: Allow
  Action:
    - 'secretsmanager:GetSecretValue'
    - 'secretsmanager:DescribeSecret'
  Resource: 'arn:aws:secretsmanager:region:account:secret:MyProject/production/*'
```

## Versioning
Secrets Manager maintains versions:
```bash
aws secretsmanager list-secret-version-ids \
  --secret-id MyProject/production/database/credentials
```

## Resource Policy
Prevents accidental deletion from outside the account.

## Best Practices
- Use KMS encryption
- Enable automatic rotation
- Use structured JSON format
- Implement least privilege access
- Use VPC endpoints for private access
- Monitor access with CloudTrail
- Use resource policies for protection
- Tag secrets appropriately
- Use separate secrets per environment
- Implement secret versioning strategy

## Cost
- $0.40/month per secret
- $0.05 per 10,000 API calls
- KMS charges apply if using custom keys

## Monitoring
CloudWatch metrics:
- SecretRetrievalCount
- SecretRotationSuccess
- SecretRotationFailure

CloudTrail events:
- GetSecretValue
- PutSecretValue
- RotateSecret
