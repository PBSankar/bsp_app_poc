# WAF CloudFormation Template

## Overview
Production-ready WAF WebACL with AWS managed rules and custom rules for comprehensive protection.

## Features
- Rate limiting
- IP blocking
- AWS managed rule sets
- SQL injection protection
- Known bad inputs blocking
- Linux-specific protections
- Geographic blocking
- CloudWatch logging
- Metrics and alarms

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| WebACLName | WebACL name | MyWebACL |
| Scope | Scope (REGIONAL/CLOUDFRONT) | REGIONAL |
| RateLimit | Rate limit per 5 min | 2000 |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Outputs
- WebACLId: WebACL ID
- WebACLArn: WebACL ARN
- IPSetArn: IP Set ARN

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-waf-stack \
  --template-body file://waf.yaml \
  --parameters \
    ParameterKey=WebACLName,ParameterValue=MyWAF \
    ParameterKey=Scope,ParameterValue=REGIONAL
```

## Associating with Resources
ALB:
```bash
aws wafv2 associate-web-acl \
  --web-acl-arn WEB_ACL_ARN \
  --resource-arn ALB_ARN
```

API Gateway:
```bash
aws wafv2 associate-web-acl \
  --web-acl-arn WEB_ACL_ARN \
  --resource-arn API_GATEWAY_ARN
```

## Managed Rules Included
- Common Rule Set: OWASP Top 10
- Known Bad Inputs: CVE patterns
- SQL Injection: SQLi protection
- Linux Rule Set: Linux-specific attacks

## Custom Rules
- Rate Limiting: 2000 requests per 5 min
- IP Blocking: Block specific IPs
- Geo Blocking: Allow US, CA, GB only

## Adding Blocked IPs
```bash
aws wafv2 update-ip-set \
  --id IP_SET_ID \
  --scope REGIONAL \
  --addresses "1.2.3.4/32" "5.6.7.8/32"
```

## Best Practices
- Start in count mode, then block
- Monitor blocked requests
- Tune rules to reduce false positives
- Use managed rules for common threats
- Implement rate limiting
- Enable logging
