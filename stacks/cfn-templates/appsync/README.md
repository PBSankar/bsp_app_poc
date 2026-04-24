# AppSync CloudFormation Template

## Overview

Production-ready AppSync GraphQL API with DynamoDB data source and resolvers.

## Features

- GraphQL API with schema
- DynamoDB data source
- Query and mutation resolvers
- API key authentication
- CloudWatch logging
- X-Ray tracing
- IAM roles

## Parameters

|Parameter|Description|Default|
|---|---|---|
|Environment|Environment name|production|
|ApiName|API name|MyGraphQLAPI|
|AuthenticationType|Auth type|API_KEY|
|LogLevel|Log level|ALL|
|EnableXRay|Enable X-Ray|true|
|ApiKeyExpiryEpoch|API key expiry epoch (Unix seconds)|1893456000|
|ProjectName|Project name|MyProject|
|Owner|Owner tag|DevOps|

## Outputs

- GraphQLApiId: API ID
- GraphQLApiUrl: API endpoint
- ApiKey: API key
- TableName: DynamoDB table

## Deployment

```bash
aws cloudformation create-stack \
  --stack-name my-appsync-stack \
  --template-body file://appsync.yaml \
  --capabilities CAPABILITY_IAM \
  --parameters \
    ParameterKey=ApiName,ParameterValue=MyAPI \
    ParameterKey=ApiKeyExpiryEpoch,ParameterValue=1893456000
```

### Optional Parameters

- Use `AuthenticationType=AMAZON_COGNITO_USER_POOLS` (or `AWS_IAM`) for stronger auth than API keys.
- Set `LogLevel=ERROR` in production to reduce logging cost/noise.

## GraphQL Operations

Query:

```graphql
query GetItem {
  getItem(id: "123") {
    id
    name
    description
  }
}
```

Mutation:

```graphql
mutation CreateItem {
  createItem(id: "123", name: "Test", description: "Description") {
    id
    name
  }
}
```

## Testing

```bash
curl -X POST \
  -H "x-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query":"{ listItems { id name } }"}' \
  https://API_ID.appsync-api.REGION.amazonaws.com/graphql
```

## Best Practices

- Use Cognito for user authentication
- Implement field-level authorization
- Enable caching for queries
- Monitor resolver performance
- Use batch operations
