# AWS CloudFormation Templates - Production Ready

Complete collection of 27 production-ready AWS CloudFormation templates with security, monitoring, and high availability built-in.

## 📦 Template Collection

| Category | Templates | Description |
|----------|-----------|-------------|
| **Compute (4)** | EC2, ECS, EKS, Lambda | Auto-scaling compute resources |
| **Networking (5)** | VPC, ELB, Route53, API Gateway, CloudFront | Network infrastructure and CDN |
| **Storage (5)** | S3, EFS, RDS, DynamoDB, ElastiCache | Persistent and cache storage |
| **Security (6)** | IAM, Cognito, KMS, Secrets Manager, WAF, Shield | Identity and threat protection |
| **Integration (5)** | SNS, SQS, EventBridge, Step Functions, AppSync | Messaging and orchestration |
| **Monitoring (1)** | CloudWatch | Observability and alerting |
| **Total** | **27 Templates** | Fully variablized and documented |

## 🚀 Quick Start

### Prerequisites
```bash
# Install AWS CLI
aws --version

# Configure credentials
aws configure
```

### Basic Deployment
```bash
# 1. Deploy VPC
aws cloudformation create-stack \
  --stack-name prod-vpc \
  --template-body file://vpc/vpc.yaml \
  --parameters ParameterKey=Environment,ParameterValue=production

# 2. Deploy RDS (depends on VPC)
aws cloudformation create-stack \
  --stack-name prod-rds \
  --template-body file://rds/rds.yaml \
  --parameters \
    ParameterKey=VPCStackName,ParameterValue=prod-vpc \
    ParameterKey=DBPassword,ParameterValue=YourSecurePassword123!

# 3. Deploy EC2 (depends on VPC)
aws cloudformation create-stack \
  --stack-name prod-ec2 \
  --template-body file://ec2/ec2.yaml \
  --capabilities CAPABILITY_IAM \
  --parameters \
    ParameterKey=VPCStackName,ParameterValue=prod-vpc \
    ParameterKey=KeyName,ParameterValue=your-key-pair
```

## 📁 Directory Structure

```
cfn-templates/
├── README.md                   # This file
├── vpc/                        # VPC with Multi-AZ subnets
├── ec2/                        # EC2 Auto Scaling Groups
├── rds/                        # RDS with Multi-AZ
├── s3/                         # S3 with encryption
├── elb/                        # Application Load Balancer
├── api-gateway/                # REST API Gateway
├── route53/                    # DNS with health checks
├── eks/                        # Kubernetes cluster
├── ecs/                        # Fargate containers
├── efs/                        # Elastic File System
├── lambda/                     # Serverless functions
├── iam/                        # Roles and policies
├── cloudfront/                 # CDN distribution
├── cloudwatch/                 # Monitoring and logs
├── kms/                        # Encryption keys
├── secrets-manager/            # Secret storage
├── sns/                        # Notification topics
├── sqs/                        # Message queues
├── dynamodb/                   # NoSQL database
├── elasticache/                # Redis cache
├── step-functions/             # Workflow orchestration
├── eventbridge/                # Event bus
├── appsync/                    # GraphQL API
├── cognito/                    # User authentication
├── waf/                        # Web application firewall
└── shield/                     # DDoS protection
```

## 🏗️ Architecture Patterns

### Three-Tier Web Application
```
Route53 → CloudFront → ALB → ECS → RDS + ElastiCache
```
**Templates:** VPC, ELB, ECS, RDS, ElastiCache, Route53, CloudFront, WAF

### Serverless Application
```
API Gateway → Lambda → DynamoDB + S3
```
**Templates:** API Gateway, Lambda, DynamoDB, S3, CloudWatch

### Microservices on Kubernetes
```
Route53 → ALB → EKS → RDS + EFS
```
**Templates:** VPC, EKS, ELB, RDS, EFS, Route53

### Event-Driven Architecture
```
EventBridge → Step Functions → Lambda → DynamoDB
```
**Templates:** EventBridge, Step Functions, Lambda, DynamoDB, SNS, SQS

### GraphQL API
```
CloudFront → AppSync → DynamoDB + Lambda
```
**Templates:** AppSync, Cognito, DynamoDB, Lambda, CloudFront

## 🔒 Security Features

All templates include:
- ✅ KMS encryption at rest
- ✅ TLS 1.2+ encryption in transit
- ✅ Least privilege IAM policies
- ✅ Security groups with minimal access
- ✅ Private subnet deployment
- ✅ CloudWatch logging
- ✅ Resource tagging
- ✅ Automated backups
- ✅ Multi-AZ deployment
- ✅ CloudWatch alarms

## 📊 Features Matrix

| Template | Encryption | Auto-Scaling | Multi-AZ | Monitoring | Backup |
|----------|:----------:|:------------:|:--------:|:----------:|:------:|
| VPC | N/A | N/A | ✅ | ✅ | N/A |
| EC2 | ✅ | ✅ | ✅ | ✅ | N/A |
| RDS | ✅ | N/A | ✅ | ✅ | ✅ |
| S3 | ✅ | N/A | ✅ | ✅ | ✅ |
| ELB | ✅ | N/A | ✅ | ✅ | N/A |
| EKS | ✅ | ✅ | ✅ | ✅ | N/A |
| ECS | N/A | ✅ | ✅ | ✅ | N/A |
| Lambda | N/A | ✅ | ✅ | ✅ | N/A |
| DynamoDB | ✅ | ✅ | ✅ | ✅ | ✅ |
| ElastiCache | ✅ | N/A | ✅ | ✅ | ✅ |

## 💰 Cost Estimates

### Small (~$500/month)
- VPC: Free
- EC2: 2x t3.medium ($60)
- RDS: db.t3.medium ($100)
- S3: 100GB ($3)
- ALB: ($25)
- Total: ~$500

### Medium (~$2,500/month)
- VPC: Free
- ECS: 10 Fargate tasks ($300)
- RDS: db.r5.large Multi-AZ ($500)
- ElastiCache: cache.r5.large ($200)
- S3: 1TB ($25)
- CloudFront: 1TB ($85)
- DynamoDB: On-demand ($100)
- Total: ~$2,500

### Large (~$10,000/month)
- EKS: Cluster + nodes ($2,000)
- RDS: db.r5.2xlarge Multi-AZ ($2,000)
- ElastiCache: Multi-node ($1,000)
- S3: 10TB ($250)
- CloudFront: 10TB ($850)
- Shield Advanced ($3,000)
- Total: ~$10,000+

## 🏷️ Tagging Strategy

All resources tagged with:
```yaml
Tags:
  - Key: Name
    Value: ${ProjectName}-${Environment}-${Resource}
  - Key: Environment
    Value: production|staging|development
  - Key: Owner
    Value: TeamName
  - Key: Project
    Value: ProjectName
  - Key: CostCenter
    Value: BillingCode
```

## 🔄 Deployment Order

1. **Foundation**: VPC, IAM, KMS
2. **Storage**: S3, RDS, DynamoDB, ElastiCache, EFS
3. **Compute**: EC2, ECS, EKS, Lambda
4. **Networking**: ELB, Route53, CloudFront
5. **Integration**: API Gateway, SNS, SQS, EventBridge
6. **Security**: Cognito, Secrets Manager, WAF, Shield
7. **Monitoring**: CloudWatch

## 🧪 Testing

### Validate Template
```bash
aws cloudformation validate-template --template-body file://template.yaml
```

### Lint Template
```bash
pip install cfn-lint
cfn-lint template.yaml
```

### Security Scan
```bash
pip install cfn-nag
cfn_nag_scan --input-path template.yaml
```

### Cost Estimate
```bash
aws cloudformation estimate-template-cost --template-body file://template.yaml
```

## 🔧 CI/CD Integration

### GitHub Actions
```yaml
name: Deploy CloudFormation
on:
  push:
    branches: [main]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: aws-actions/configure-aws-credentials@v1
        with:
          aws-region: us-east-1
      - run: |
          aws cloudformation deploy \
            --stack-name my-stack \
            --template-file template.yaml \
            --capabilities CAPABILITY_IAM
```

## 📝 Common Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| ProjectName | Project identifier | MyProject |
| Owner | Resource owner | DevOps |
| VPCStackName | VPC stack for imports | - |

## 🛠️ Troubleshooting

### Stack Creation Failed
```bash
# Check events
aws cloudformation describe-stack-events --stack-name my-stack

# Check resources
aws cloudformation describe-stack-resources --stack-name my-stack
```

### Update Stack
```bash
aws cloudformation update-stack \
  --stack-name my-stack \
  --template-body file://template.yaml \
  --parameters ParameterKey=Environment,ParameterValue=production
```

### Delete Stack
```bash
aws cloudformation delete-stack --stack-name my-stack
```

## 📚 Documentation

Each template includes:
- **README.md**: Detailed documentation
- **Parameters**: All configurable options
- **Outputs**: Exported values
- **Examples**: Deployment commands
- **Best Practices**: AWS recommendations

## ⚠️ Important Notes

- Always test in non-production first
- Review templates before deployment
- Backup data before modifications
- Monitor costs after deployment
- Keep templates version controlled
- Update templates regularly
- Follow AWS Well-Architected Framework

## 🤝 Contributing

1. Fork repository
2. Create feature branch
3. Follow existing structure
4. Add comprehensive README
5. Test thoroughly
6. Submit pull request

## 📞 Support

- Check module README files
- Review CloudFormation events
- Check CloudWatch logs
- Consult AWS documentation
- Open GitHub issue

## 📖 Resources

- [AWS CloudFormation Docs](https://docs.aws.amazon.com/cloudformation/)
- [AWS Well-Architected](https://aws.amazon.com/architecture/well-architected/)
- [AWS Pricing Calculator](https://calculator.aws/)
- [AWS Security Best Practices](https://aws.amazon.com/security/best-practices/)

---

**Version**: 2.0.0  
**Templates**: 27  
**Last Updated**: 2024  
**License**: MIT  
**Maintained By**: DevOps Team
