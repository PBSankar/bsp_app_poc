# VPC CloudFormation Template

## Overview
Production-ready VPC with public and private subnets across multiple availability zones, NAT gateways, and internet gateway.

## Architecture
- VPC with configurable CIDR block
- 2 Public Subnets (across 2 AZs)
- 2 Private Subnets (across 2 AZs)
- Internet Gateway for public subnets
- 2 NAT Gateways (one per AZ) for high availability
- Route tables for public and private subnets

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| VpcCIDR | VPC CIDR block | 10.0.0.0/16 |
| PublicSubnet1CIDR | Public subnet 1 CIDR | 10.0.1.0/24 |
| PublicSubnet2CIDR | Public subnet 2 CIDR | 10.0.2.0/24 |
| PrivateSubnet1CIDR | Private subnet 1 CIDR | 10.0.10.0/24 |
| PrivateSubnet2CIDR | Private subnet 2 CIDR | 10.0.11.0/24 |
| PrimaryAzIndex | Index of first AZ from `GetAZs` | 0 |
| SecondaryAzIndex | Index of second AZ from `GetAZs` | 1 |
| EnableDnsHostnames | Enable DNS hostnames | true |
| EnableDnsSupport | Enable DNS support | true |
| ProjectName | Project name for tagging | MyProject |
| Owner | Owner tag value | DevOps |

> CIDR parameters include input validation to enforce IPv4 CIDR format.

## Outputs
- VPCId: VPC identifier
- PublicSubnet1Id: Public subnet 1 identifier
- PublicSubnet2Id: Public subnet 2 identifier
- PrivateSubnet1Id: Private subnet 1 identifier
- PrivateSubnet2Id: Private subnet 2 identifier

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-vpc-stack \
  --template-body file://vpc.yaml \
  --parameters \
    ParameterKey=Environment,ParameterValue=production \
    ParameterKey=ProjectName,ParameterValue=MyProject
```

## Cost Considerations
- NAT Gateways incur hourly charges and data processing fees
- Elastic IPs are free when associated with running instances
