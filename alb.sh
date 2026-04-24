#!/bin/bash
# Run this from local terminal (WSL/bash)
#
export PROD_URL=http://a1e01898cabc14dd796299d35669a6c9-818058aaa264da13.elb.us-east-1.amazonaws.com/
# # ALB traffic
# ALB_URL=$(aws cloudformation describe-stacks --stack-name poc-alb-stack --query "Stacks[0].Outputs[?OutputKey=='ALBDnsName'].OutputValue" --output text --region us-east-1)
# echo "=== Generating ALB traffic: http://$ALB_URL ==="
 for i in $(seq 1 300); do curl -s -o /dev/null http://$ALB_URL; done &

# # EKS traffic
 PROD_URL=$(kubectl get svc app-svc -o jsonpath='{.status.loadBalancer.ingress[0].hostname}' 2>/dev/null)
 echo "=== Generating EKS traffic: http://$PROD_URL ==="
 for i in $(seq 1 300); do curl -s -o /dev/null http://$PROD_URL; done &
#
# # Wait for background jobs
 wait
 echo "=== Done. Wait 3-5 minutes then check dashboard ==="
# 
