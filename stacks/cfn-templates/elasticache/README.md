# ElastiCache CloudFormation Template

## Overview
Production-ready ElastiCache Redis cluster with encryption, Multi-AZ, and automatic failover.

## Features
- Redis replication group
- Multi-AZ deployment
- Automatic failover
- Encryption at rest and in transit
- Automated backups
- Custom parameter group
- CloudWatch alarms

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| VPCStackName | VPC stack name | - |
| ClusterName | Cluster name | my-redis-cluster |
| Engine | Cache engine | redis |
| NodeType | Node type | cache.t3.medium |
| NumCacheNodes | Number of nodes | 2 |
| EngineVersion | Engine version | 7.0 |
| Port | Port number | 6379 |
| AutomaticFailoverEnabled | Enable failover | true |
| MultiAZEnabled | Enable Multi-AZ | true |
| SnapshotRetentionLimit | Backup retention (days) | 7 |
| SnapshotWindow | Backup window | 03:00-05:00 |
| MaintenanceWindow | Maintenance window | sun:05:00-sun:07:00 |

## Outputs
- ReplicationGroupId: Replication group ID
- PrimaryEndpoint: Primary endpoint
- PrimaryPort: Port number
- SecurityGroupId: Security group ID

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-elasticache-stack \
  --template-body file://elasticache.yaml \
  --parameters \
    ParameterKey=VPCStackName,ParameterValue=my-vpc-stack \
    ParameterKey=ClusterName,ParameterValue=my-redis
```

## Connection Examples
Python:
```python
import redis
r = redis.Redis(
    host='endpoint.cache.amazonaws.com',
    port=6379,
    ssl=True,
    decode_responses=True
)
r.set('key', 'value')
```

Node.js:
```javascript
const redis = require('redis');
const client = redis.createClient({
  socket: {
    host: 'endpoint.cache.amazonaws.com',
    port: 6379,
    tls: true
  }
});
```

## Best Practices
- Use Multi-AZ for high availability
- Enable encryption in transit
- Monitor memory usage
- Configure appropriate eviction policy
- Regular backups
