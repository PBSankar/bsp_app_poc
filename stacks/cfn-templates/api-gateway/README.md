# API Gateway CloudFormation Template

## Overview

Production-ready REST API Gateway with authentication, throttling, caching, logging, and monitoring.

## Features

- Regional REST API endpoint
- IAM authentication
- API key and usage plans
- Request throttling and quotas
- Optional caching
- Conditional execution logging and CloudWatch metrics
- X-Ray tracing
- CloudWatch alarms for errors
- Mock integration (replace with actual backend)

## Parameters

|Parameter|Description|Default|
|---|---|---|
|Environment|Environment name|production|
|ApiName|API name|MyAPI|
|ApiDescription|API description|Production API Gateway|
|StageName|Stage name|prod|
|ThrottleBurstLimit|Burst limit|5000|
|ThrottleRateLimit|Rate limit (req/sec)|10000|
|EnableAccessLogging|Enable execution logging in method settings|true|
|EnableXRayTracing|Enable X-Ray tracing|true|
|EnableCaching|Enable caching|true|
|CacheTTL|Cache TTL (seconds)|300|
|CacheSize|Cache size (GB)|0.5|
|ProjectName|Project name|MyProject|
|Owner|Owner tag|DevOps|

## Outputs

- ApiId: API Gateway ID
- ApiEndpoint: API endpoint URL
- ApiKeyId: API key ID

## Deployment

```bash
aws cloudformation create-stack \
  --stack-name my-api-stack \
  --template-body file://api-gateway.yaml \
  --capabilities CAPABILITY_IAM \
  --parameters \
    ParameterKey=ApiName,ParameterValue=MyAPI \
    ParameterKey=Environment,ParameterValue=production
```

### Optional Parameters

- Set `EnableCaching=false` for low-latency dynamic APIs that should bypass cache.
- Set `EnableAccessLogging=false` to reduce log volume/cost in non-production environments.
- Tune `ThrottleBurstLimit` and `ThrottleRateLimit` to match client traffic patterns.

## Usage

After deployment, retrieve the API key:

```bash
aws apigateway get-api-key \
  --api-key <ApiKeyId> \
  --include-value
```

Make requests with the API key:

```bash
curl -H "x-api-key: YOUR_API_KEY" \
  https://API_ID.execute-api.REGION.amazonaws.com/prod/items
```

## Customization

Replace the mock integration with your actual backend:

- Lambda function
- HTTP endpoint
- AWS service integration

## Monitoring

- 4XXError alarm: Triggers when client errors > 10 in 10 minutes
- 5XXError alarm: Triggers when server errors > 5 in 5 minutes
- CloudWatch execution logs and request metrics
- X-Ray for distributed tracing

## Cost Optimization

- Caching reduces backend calls
- Throttling prevents abuse
- Usage plans control API consumption
