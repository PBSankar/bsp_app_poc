# PoC — 3-Stage CI/CD Pipeline (CI → Test → Production on EKS)

## Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    Infrastructure Pipeline (codepipeline.yaml)          │
│                                                                         │
│  CodeCommit push → EventBridge trigger                                  │
│                                                                         │
│  1. Source            CodeCommit → SourceArtifact                       │
│  2. Validate          CodeBuild  → validate all CFN templates           │
│  3. SecurityScan      CodeBuild  → cfn-nag + checkov + detect-secrets   │
│  4. Plan              CodeBuild  → create CFN change sets (all 8 stacks)│
│  5. ApprovalToApply   Manual     → review plan, approve                 │
│  6. Apply             CodeBuild  → ECR → VPC → ALB → EC2 → ECS → CW   │
│                                    → Prod ALB → EKS                     │
│  7. ApprovalToDestroy Manual     → confirm teardown                     │
│  8. Destroy           CodeBuild  → EKS → CW → ECS → Prod ALB → ALB    │
│                                    → EC2 → ECR → VPC                    │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│              App Pipeline — 3-Stage CI/CD (app-pipeline.yaml)           │
│                                                                         │
│  CodeCommit push → EventBridge trigger                                  │
│                                                                         │
│  ┌─── CI ──────────────────────────────────────────────────────────┐   │
│  │ 1. Source            CodeCommit → SourceArtifact                │   │
│  │ 2. Build             CodeBuild  → docker build → push to ECR   │   │
│  │ 3. SecurityScan      CodeBuild  → hadolint + checkov + secrets │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─── Continuous Delivery (Test) ──────────────────────────────────┐   │
│  │ 4. ApprovalToDeploy  Manual     → approve for test deploy       │   │
│  │ 5. DeployToTest      CodeBuild  → ECS task def → update-service │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌─── Continuous Deployment (Production) ──────────────────────────┐   │
│  │ 6. ApprovalToProd    Manual     → approve for production deploy │   │
│  │ 7. DeployToProd      CodeBuild  → kubectl apply → EKS rollout  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────┘

                              │
            ┌─────────────────┴─────────────────┐
            │                                     │
     ┌──────▼──────────────┐       ┌──────────────▼──────────────┐
     │  TEST (ECS Fargate)  │       │  PRODUCTION (EKS)           │
     │  ALB → ECS tasks     │       │  NLB → K8s Pods             │
     │  CloudWatch Logs     │       │  Rolling updates             │
     └─────────────────────┘       └─────────────────────────────┘
```

## Repository Structure

```
poc-app/                               # Demo application (Flask + Gunicorn)
├── Dockerfile
├── .dockerignore
├── app.py                             # Flask app with version, feature flags, infra card
└── requirements.txt

PoC_codecommit/
├── codepipeline.yaml                  # Infrastructure pipeline stack
├── commands.txt                       # Quick-reference deploy commands
├── app-pipeline/
│   ├── app-pipeline.yaml              # App deployment pipeline stack (CI/CD)
│   └── buildspec/
│       ├── build.yml                  # Docker build + ECR push
│       ├── scan.yml                   # App security scan (hadolint, checkov, secrets, ECR)
│       ├── deploy.yml                 # ECS task def update + service deploy (Test)
│       └── deploy-prod.yml            # kubectl apply to EKS (Production)
├── buildspec/
│   ├── validate.yml                   # CFN template validation (all 8 templates)
│   ├── scan.yml                       # Security scan — cfn-nag, checkov, detect-secrets
│   ├── plan.yml                       # CFN change set creation (all 8 stacks)
│   ├── apply.yml                      # Stack deployment (all 8 stacks)
│   └── destroy.yml                    # Stack deletion (reverse order)
├── k8s/
│   └── deployment.yaml                # Kubernetes Deployment + LoadBalancer Service
├── parameters/
│   └── poc.json                       # Parameter values for all stacks
└── security/
    ├── cfn-nag-suppress.yml           # cfn-nag suppression rules
    └── secrets-baseline.json          # detect-secrets baseline

stacks/cfn-templates/
├── vpc/vpc.yaml                       # VPC, subnets, NAT gateways, flow logs
├── ec2/ec2_simple.yaml                # EC2 ASG with CloudWatch agent
├── ecs/ecs.yaml                       # ECS Fargate cluster + service + ALB wiring
├── alb/alb.yaml                       # Application Load Balancer (Test + Prod)
├── ecr/ecr.yaml                       # ECR repository
├── eks/eks.yaml                       # EKS cluster + managed node group (Production)
└── cloudwatch/cloudwatch.yaml         # 9-widget dashboard, alarms, log groups
```

---

## Setup — Step by Step

### Step 1: Create EC2 Key Pair

```bash
aws ec2 create-key-pair --key-name poc-keypair --region us-east-1 \
  --query "KeyMaterial" --output text > poc-keypair.pem
chmod 400 poc-keypair.pem
```

### Step 2: Deploy the Infrastructure Pipeline Stack

```bash
aws cloudformation deploy \
  --stack-name poc-infra-pipeline \
  --template-file PoC_codecommit/codepipeline.yaml \
  --parameter-overrides \
      ProjectName=bsp-poc \
      Environment=test \
      RepositoryName=aws-cloudformation-templates \
      BranchName=master \
      ApprovalEmail=<email> \
      Ec2KeyPairName=poc-keypair \
      AlbStackName=poc-alb-stack \
      EcrStackName=poc-ecr-stack \
      EksStackName=poc-eks-stack \
      ProdAlbStackName=poc-prod-alb-stack \
      AppName=app \
  --capabilities CAPABILITY_NAMED_IAM \
  --region us-east-1
```

### Step 3: Push Code to Trigger the Infrastructure Pipeline

```bash
git push origin master
```

Approve the `ApprovalToApply` stage in the CodePipeline console. Wait for Apply to complete.

### Step 4: Deploy the App Pipeline Stack

```bash
aws cloudformation deploy \
  --stack-name poc-app-pipeline \
  --template-file PoC_codecommit/app-pipeline/app-pipeline.yaml \
  --parameter-overrides \
      ProjectName=bsp-poc \
      Environment=test \
      AppName=app \
      RepositoryName=aws-cloudformation-templates \
      BranchName=master \
      EcsStackName=poc-ecs-stack \
      AlbStackName=poc-alb-stack \
      EcrStackName=poc-ecr-stack \
      EksStackName=poc-eks-stack \
      AppDockerfilePath=poc-app \
      ApprovalEmail=<email> \
  --capabilities CAPABILITY_NAMED_IAM \
  --region us-east-1
```

### Step 5: Grant EKS Access to the App Pipeline CodeBuild Role

```bash
EKS_CLUSTER=$(aws cloudformation describe-stacks \
  --stack-name poc-eks-stack --region us-east-1 \
  --query "Stacks[0].Outputs[?OutputKey=='ClusterName'].OutputValue" --output text)

aws eks update-cluster-config \
  --name $EKS_CLUSTER --region us-east-1 \
  --access-config authenticationMode=API_AND_CONFIG_MAP

sleep 30

aws eks create-access-entry \
  --cluster-name $EKS_CLUSTER \
  --principal-arn arn:aws:iam::<account-id>:role/bsp-poc-app-codebuild-role \
  --region us-east-1

aws eks associate-access-policy \
  --cluster-name $EKS_CLUSTER \
  --principal-arn arn:aws:iam::<account-id>:role/bsp-poc-app-codebuild-role \
  --policy-arn arn:aws:eks::aws:cluster-access-policy/AmazonEKSClusterAdminPolicy \
  --access-scope type=cluster \
  --region us-east-1
```

### Step 6: Push Code to Trigger the App Pipeline

```bash
git push origin master
```

---

## Demo: Releasing a New Version

The demo shows a code change flowing through the full CI/CD pipeline with a visible UI change.

### 1. Show Current State

Open both URLs in browser tabs:
- **Test**: `http://<test-alb-dns>` (shows TEST badge, yellow)
- **Prod**: `http://<eks-nlb-dns>` (shows PRODUCTION badge, green)

### 2. Make a Code Change

Edit `poc-app/app.py` — change the look & feel, version, or features:

```python
# Change version
APP_VERSION = os.getenv("APP_VERSION", "3.0.0")

# Add/toggle features
FEATURES = {
    "dashboard": True,
    "notifications": True,
    "dark-mode": True,
    "ai-assistant": True,      # ← new feature
}
```

Or change the visual theme (background, colors, banner text, add cards, etc.).

### 3. Commit and Push

```bash
git add poc-app/app.py
git commit -m "feat: v3.0 - add ai-assistant feature flag"
git push origin master
```

### 4. Watch the Pipeline

1. **CI** runs automatically (Build → Security Scan)
2. **Approve** Test deployment → refresh Test URL to see new UI
3. **Approve** Prod deployment → refresh Prod URL to see new UI

Both environments show the same app with different environment badges.

### Get Test URL (ECS ALB)

```bash
aws cloudformation describe-stacks \
  --stack-name poc-alb-stack \
  --query "Stacks[0].Outputs[?OutputKey=='ALBDnsName'].OutputValue" \
  --output text --region us-east-1
```

### Get Production URL (EKS NLB)

```bash
kubectl get svc app-svc -o jsonpath='{.status.loadBalancer.ingress[0].hostname}'
```

---

## CloudWatch Observability

### Log Groups

| Log Group | Source | Retention | Use For |
|-----------|--------|-----------|---------|
| `/vpc/<project>-<env>-flow-logs` | VPC Flow Logs | 30d | Network traffic, ACCEPT/REJECT, DDoS detection |
| `/ec2/<project>-<env>` | EC2 CloudWatch Agent | 30d | OS logs, service events, disk usage |
| `/ecs/<cluster>-<env>` | ECS Fargate Container | 30d | App stdout/stderr, HTTP access logs |
| `/codebuild/<project>-<env>` | CodeBuild Stages | 90d | Build logs, scan findings, deploy output |
| `/aws/eks/<cluster>-production/cluster` | EKS Control Plane | 30d | API audit, authenticator, scheduler events |
| `/eks/<cluster>-production/app` | EKS App (Fluent Bit) | 30d | Pod stdout, rolling update logs |

### Dashboard: `bsp-poc-test-overview` — 9 Widgets

| # | Widget | Type | What It Shows |
|---|--------|------|---------------|
| 1 | EC2 CPU Utilisation | metric | ASG average CPU over time |
| 2 | ECS CPU & Memory | metric | Fargate task CPU + memory % |
| 3 | EKS Node CPU & Memory | metric | Container Insights node metrics |
| 4 | EKS Pod Count & Restarts | metric | Running containers + restart count |
| 5 | ALB Request Count & 5xx | metric | Traffic volume + error rate |
| 6 | ECS Container Logs (live) | log table | Real-time app stdout from ECS |
| 7 | EKS App Logs (Fluent Bit) | log table | Real-time pod logs from EKS |
| 8 | VPC Flow Log Summary | log table | Top traffic flows by src/dst/action |
| 9 | CodeBuild Failure Count | log bar | Hourly build failure trend |

### CloudWatch Metrics Monitored

**EC2 Instances:**

| Metric | What It Measures | Alarm Threshold |
|--------|-----------------|-----------------|
| CPUUtilization | % CPU used | > 80% sustained (5 min) |
| StatusCheckFailed | HW/OS health | >= 1 (immediate) |
| NetworkIn/Out | Bytes/sec transferred | > 500MB in 5 min |
| DiskReadOps | Disk I/O rate | Dashboard only |

**ECS Fargate:**

| Metric | What It Measures | Alarm Threshold |
|--------|-----------------|-----------------|
| CPUUtilization | Task-level CPU % | > 80% (5 min) |
| MemoryUtilization | Task-level memory % | > 80% (5 min) |
| RunningTaskCount | Healthy task count | < 1 (immediate) |

**EKS — Container Insights:**

| Metric | What It Measures | Alarm Threshold |
|--------|-----------------|-----------------|
| pod_cpu_utilization | Per-pod CPU % | > 80% (5 min) |
| pod_memory_utilization | Per-pod memory % | > 80% (5 min) |
| node_cpu_utilization | Node CPU % | > 80% (5 min) |
| node_memory_utilization | Node memory % | > 80% (5 min) |
| cluster_failed_node_count | Failed nodes | >= 1 (immediate) |
| pod_number_of_container_restarts | OOM/crash restarts | Dashboard only |

**ALB & Application:**

| Metric | What It Measures | Alarm Threshold |
|--------|-----------------|-----------------|
| RequestCount | Requests per second | Dashboard only |
| HTTPCode_ELB_5XX_Count | Backend error count | > 10 in 5 min |
| TargetResponseTime | Latency in seconds | > 2s (5 min) |
| UnHealthyHostCount | Unhealthy targets | >= 1 (immediate) |

---

## Teardown

### Option A: Via Pipeline

Approve the `ApprovalToDestroy` stage in the CodePipeline console.

### Option B: Manual Teardown

```bash
# Delete in reverse dependency order
aws cloudformation delete-stack --stack-name poc-eks-stack --region us-east-1
aws cloudformation wait stack-delete-complete --stack-name poc-eks-stack --region us-east-1

aws cloudformation delete-stack --stack-name poc-cw-stack --region us-east-1
aws cloudformation wait stack-delete-complete --stack-name poc-cw-stack --region us-east-1

aws cloudformation delete-stack --stack-name poc-ecs-stack --region us-east-1
aws cloudformation wait stack-delete-complete --stack-name poc-ecs-stack --region us-east-1

aws cloudformation delete-stack --stack-name poc-prod-alb-stack --region us-east-1
aws cloudformation wait stack-delete-complete --stack-name poc-prod-alb-stack --region us-east-1

aws cloudformation delete-stack --stack-name poc-alb-stack --region us-east-1
aws cloudformation wait stack-delete-complete --stack-name poc-alb-stack --region us-east-1

aws cloudformation delete-stack --stack-name poc-ec2-stack --region us-east-1
aws cloudformation wait stack-delete-complete --stack-name poc-ec2-stack --region us-east-1

aws cloudformation delete-stack --stack-name poc-ecr-stack --region us-east-1
aws cloudformation wait stack-delete-complete --stack-name poc-ecr-stack --region us-east-1

aws cloudformation delete-stack --stack-name poc-vpc-stack --region us-east-1
aws cloudformation wait stack-delete-complete --stack-name poc-vpc-stack --region us-east-1

# Delete pipeline stacks last
aws cloudformation delete-stack --stack-name poc-app-pipeline --region us-east-1
aws cloudformation wait stack-delete-complete --stack-name poc-app-pipeline --region us-east-1

aws cloudformation delete-stack --stack-name poc-infra-pipeline --region us-east-1
aws cloudformation wait stack-delete-complete --stack-name poc-infra-pipeline --region us-east-1
```

---

## IAM Permissions Required

The deploying IAM user/role needs:
`cloudformation:*`, `codepipeline:*`, `codebuild:*`, `codecommit:*`,
`s3:*`, `iam:*`, `sns:*`, `events:*`, `ec2:*`, `ecs:*`, `ecr:*`,
`eks:*`, `elasticloadbalancing:*`, `autoscaling:*`, `application-autoscaling:*`,
`logs:*`, `cloudwatch:*`, `kms:*`
