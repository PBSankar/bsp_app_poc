# S3 CloudFormation Template

## Overview

Production-ready S3 bucket with encryption, versioning, lifecycle policies, access logging, and security best practices.

## Features

- Configurable encryption (`aws:kms` with CMK, or AES256 fallback)
- Versioning enabled
- Lifecycle policies (IA, Glacier transitions)
- Access logging to separate bucket
- Block public access
- Secure transport enforcement
- EventBridge notifications
- Automatic cleanup of incomplete multipart uploads

## Parameters

|Parameter|Description|Default|
|---|---|---|
|Environment|Environment name|production|
|BucketName|S3 bucket name (globally unique)|-|
|EnableVersioning|Enable versioning|true|
|EnableEncryption|Enable KMS encryption (falls back to AES256 when false)|true|
|EnableAccessLogging|Enable access logging|true|
|TransitionToIADays|Days to IA transition|90|
|TransitionToGlacierDays|Days to Glacier transition|180|
|ExpirationDays|Days before current object expiration|365|
|BlockPublicAccess|Block public access|true|
|ProjectName|Project name|MyProject|
|Owner|Owner tag|DevOps|

## Outputs

- BucketName: S3 bucket name
- BucketArn: S3 bucket ARN
- KMSKeyId: KMS key ID

## Deployment

```bash
aws cloudformation create-stack \
  --stack-name my-s3-stack \
  --template-body file://s3.yaml \
  --parameters \
    ParameterKey=BucketName,ParameterValue=my-unique-bucket-name-12345 \
    ParameterKey=Environment,ParameterValue=production
```

### Optional Parameters

- Set `EnableEncryption=false` to use AES256 instead of KMS-managed encryption.
- Set `EnableAccessLogging=false` to skip creation/use of the logging bucket.
- Tune `TransitionToIADays`, `TransitionToGlacierDays`, and `ExpirationDays` for your retention policy.

## Security Features

- Enforces HTTPS/TLS for all requests
- Requires KMS encryption for uploads
- Blocks all public access by default
- Access logging enabled
- Versioning for data protection

## Lifecycle Management

- Transitions to Standard-IA after 90 days
- Transitions to Glacier after 180 days
- Expires current objects after configured `ExpirationDays`
- Deletes old versions after 30 days
- Cleans up incomplete multipart uploads after 7 days

## Cost Optimization

- Automatic transition to cheaper storage classes
- Cleanup of incomplete uploads
- Old version expiration
