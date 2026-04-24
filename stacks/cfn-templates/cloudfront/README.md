# CloudFront CloudFormation Template

## Overview
Production-ready CloudFront distribution with S3 origin, custom cache policies, security headers, and logging.

## Features
- S3 origin with Origin Access Identity
- Custom domain support with ACM certificate
- HTTP/2 and HTTP/3 support
- Custom cache policy
- Security headers (HSTS, CSP, X-Frame-Options)
- Gzip and Brotli compression
- Custom error responses for SPA
- Access logging
- IPv6 enabled

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| DomainName | Custom domain name | - |
| CertificateArn | ACM certificate ARN (us-east-1) | - |
| OriginBucketName | S3 origin bucket name | - |
| PriceClass | Price class | PriceClass_100 |
| MinTTL | Minimum TTL (seconds) | 0 |
| DefaultTTL | Default TTL (seconds) | 86400 |
| MaxTTL | Maximum TTL (seconds) | 31536000 |
| EnableLogging | Enable access logging | true |
| LogBucketName | Log bucket name | - |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Outputs
- DistributionId: CloudFront distribution ID
- DistributionDomainName: Distribution domain name
- OriginAccessIdentityId: OAI ID

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-cloudfront-stack \
  --template-body file://cloudfront.yaml \
  --parameters \
    ParameterKey=OriginBucketName,ParameterValue=my-origin-bucket \
    ParameterKey=DomainName,ParameterValue=cdn.example.com \
    ParameterKey=CertificateArn,ParameterValue=arn:aws:acm:us-east-1:account:certificate/id
```

## S3 Bucket Policy
Add this policy to your origin bucket:
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": {
      "AWS": "arn:aws:iam::cloudfront:user/CloudFront Origin Access Identity OAI_ID"
    },
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::bucket-name/*"
  }]
}
```

## Route53 Configuration
Create an A record pointing to CloudFront:
```yaml
Type: AWS::Route53::RecordSet
Properties:
  HostedZoneId: Z123456
  Name: cdn.example.com
  Type: A
  AliasTarget:
    HostedZoneId: Z2FDTNDATAQYW2
    DNSName: !GetAtt Distribution.DomainName
```

## Cache Invalidation
```bash
aws cloudfront create-invalidation \
  --distribution-id DISTRIBUTION_ID \
  --paths "/*"
```

## Price Classes
- PriceClass_100: US, Canada, Europe
- PriceClass_200: Above + Asia, Africa, South America
- PriceClass_All: All edge locations

## Security Headers
- Strict-Transport-Security: Enforces HTTPS
- X-Content-Type-Options: Prevents MIME sniffing
- X-Frame-Options: Prevents clickjacking
- X-XSS-Protection: XSS protection
- Referrer-Policy: Controls referrer information

## SPA Support
Custom error responses redirect 403/404 to index.html for client-side routing.

## Monitoring
- CloudWatch metrics for requests, errors, bytes
- Access logs in S3 for detailed analysis
- Real-time logs available (additional cost)
