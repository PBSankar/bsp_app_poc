# Route53 CloudFormation Template

## Overview

Production-ready Route53 hosted zone with health checks, failover routing, and CloudWatch alarms.

## Features

- Hosted zone for domain management
- Health checks for endpoints
- Failover routing (primary/secondary)
- WWW subdomain CNAME
- CloudWatch alarm for health check failures
- Latency measurement
- SNI support for HTTPS health checks

## Parameters

|Parameter|Description|Default|
|---|---|---|
|Environment|Environment name|production|
|DomainName|Domain name|-|
|PrimaryEndpoint|Primary endpoint DNS name|-|
|SecondaryEndpoint|Secondary endpoint DNS name (optional)|-|
|PrimaryAliasHostedZoneId|Hosted zone ID for primary alias target|-|
|SecondaryAliasHostedZoneId|Hosted zone ID for secondary alias target (optional)|same as primary|
|HealthCheckProtocol|Health check protocol|HTTPS|
|HealthCheckPort|Health check port|443|
|HealthCheckPath|Health check path|/health|
|HealthCheckInterval|Check interval (seconds)|30|
|FailureThreshold|Failure threshold|3|
|ProjectName|Project name|MyProject|
|Owner|Owner tag|DevOps|
|AlarmNotificationTopicArn|SNS topic ARN for alarm notifications (optional)|-|

## Outputs

- HostedZoneId: Hosted zone ID
- NameServers: Name servers for domain registration
- DomainName: Domain name
- PrimaryHealthCheckId: Primary health check ID

## Deployment

```bash
aws cloudformation create-stack \
  --stack-name my-route53-stack \
  --template-body file://route53.yaml \
  --parameters \
    ParameterKey=DomainName,ParameterValue=example.com \
    ParameterKey=PrimaryEndpoint,ParameterValue=my-alb-123456.us-east-1.elb.amazonaws.com \
    ParameterKey=PrimaryAliasHostedZoneId,ParameterValue=Z35SXDOTRQ7X7K \
    ParameterKey=SecondaryEndpoint,ParameterValue=my-alb-backup-789012.us-west-2.elb.amazonaws.com \
    ParameterKey=SecondaryAliasHostedZoneId,ParameterValue=Z1H1FL5HABSF5 \
    ParameterKey=AlarmNotificationTopicArn,ParameterValue=arn:aws:sns:us-east-1:123456789012:route53-alerts
```

### Optional Parameters

- Omit `SecondaryEndpoint` and `SecondaryAliasHostedZoneId` for primary-only routing.
- Omit `AlarmNotificationTopicArn` if alarm notifications are not required.
- Tune `HealthCheckInterval`, `FailureThreshold`, and `HealthCheckPath` to match app behavior.

## Post-Deployment Steps

1. Update domain registrar with Route53 name servers (from NameServers output)
2. Wait for DNS propagation (up to 48 hours)
3. Verify DNS resolution:

```bash
nslookup example.com
dig example.com
```

## Failover Configuration

- Primary endpoint serves traffic when healthy
- Secondary endpoint takes over when primary fails
- Health checks run every 30 seconds
- Failover triggers after 3 consecutive failures

## Health Check Monitoring

- CloudWatch alarm monitors primary endpoint
- Alarm triggers when health check fails
- Optional SNS notifications can be enabled via `AlarmNotificationTopicArn`

## DNS Records Created

- A record: example.com → Primary endpoint (with failover)
- CNAME record: `www.example.com` → `example.com`

## Cost Considerations

- $0.50/month per hosted zone
- $0.50/month per health check
- Query charges apply
