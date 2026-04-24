# EKS CloudFormation Template

## Overview
Production-ready Amazon EKS cluster with managed node groups, OIDC provider, and comprehensive logging.

## Features
- EKS cluster with configurable Kubernetes version
- Managed node group with auto-scaling
- Private and public endpoint access
- OIDC provider for IAM roles for service accounts
- CloudWatch logging for all control plane components
- SSM access to nodes
- Security groups for cluster and nodes
- CloudWatch alarms for monitoring

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| VPCStackName | VPC stack name | - |
| ClusterName | EKS cluster name | my-eks-cluster |
| KubernetesVersion | Kubernetes version | 1.28 |
| NodeInstanceType | Node instance type | t3.medium |
| NodeGroupMinSize | Minimum nodes | 2 |
| NodeGroupMaxSize | Maximum nodes | 6 |
| NodeGroupDesiredSize | Desired nodes | 3 |
| NodeVolumeSize | Node volume size (GB) | 50 |
| EnableClusterLogging | Enable logging | true |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

> `EnableClusterLogging` now controls whether control plane logging is configured in the template.

## Prerequisites
- VPC stack deployed with private subnets
- kubectl installed locally
- AWS CLI configured

## Outputs
- ClusterName: EKS cluster name
- ClusterEndpoint: API server endpoint
- ClusterSecurityGroupId: Security group ID
- OIDCProviderArn: OIDC provider ARN
- NodeInstanceRoleArn: Node IAM role ARN

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-eks-stack \
  --template-body file://eks.yaml \
  --capabilities CAPABILITY_IAM \
  --parameters \
    ParameterKey=VPCStackName,ParameterValue=my-vpc-stack \
    ParameterKey=ClusterName,ParameterValue=my-cluster
```

## Post-Deployment Configuration
Update kubeconfig:
```bash
aws eks update-kubeconfig \
  --name my-cluster-production \
  --region us-east-1
```

Verify cluster:
```bash
kubectl get nodes
kubectl get pods -A
```

## Install Essential Add-ons
```bash
# AWS Load Balancer Controller
kubectl apply -k "github.com/aws/eks-charts/stable/aws-load-balancer-controller//crds?ref=master"

# Metrics Server
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml

# Cluster Autoscaler
kubectl apply -f https://raw.githubusercontent.com/kubernetes/autoscaler/master/cluster-autoscaler/cloudprovider/aws/examples/cluster-autoscaler-autodiscover.yaml
```

## IAM Roles for Service Accounts (IRSA)
Use the OIDC provider to create IAM roles for Kubernetes service accounts:
```bash
eksctl create iamserviceaccount \
  --cluster=my-cluster-production \
  --namespace=default \
  --name=my-service-account \
  --attach-policy-arn=arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess \
  --approve
```

## Monitoring
- CloudWatch Container Insights for metrics
- Control plane logs in CloudWatch Logs
- CloudWatch alarm for failed nodes

## Security Best Practices
- Nodes in private subnets
- Security groups restrict access
- OIDC for fine-grained IAM permissions
- SSM for secure node access (no SSH keys)
- Regular Kubernetes version updates
