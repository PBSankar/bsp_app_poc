# Cognito CloudFormation Template

## Overview
Production-ready Cognito User Pool with MFA, advanced security, and identity pool.

## Features
- User Pool with email/password auth
- MFA support (SMS and TOTP)
- Advanced security features
- Identity Pool for AWS credentials
- User groups (Admins, Users)
- Password policy enforcement
- Account recovery
- Token revocation

## Parameters
| Parameter | Description | Default |
|-----------|-------------|---------|
| Environment | Environment name | production |
| UserPoolName | User pool name | MyUserPool |
| MfaConfiguration | MFA setting | OPTIONAL |
| EnableAdvancedSecurity | Advanced security | true |
| PasswordMinLength | Min password length | 12 |
| ProjectName | Project name | MyProject |
| Owner | Owner tag | DevOps |

## Outputs
- UserPoolId: User pool ID
- UserPoolArn: User pool ARN
- UserPoolClientId: Client ID
- IdentityPoolId: Identity pool ID
- UserPoolDomain: Hosted UI domain

## Deployment
```bash
aws cloudformation create-stack \
  --stack-name my-cognito-stack \
  --template-body file://cognito.yaml \
  --capabilities CAPABILITY_IAM \
  --parameters \
    ParameterKey=UserPoolName,ParameterValue=MyApp
```

## User Operations
Sign up:
```bash
aws cognito-idp sign-up \
  --client-id CLIENT_ID \
  --username user@example.com \
  --password Password123! \
  --user-attributes Name=email,Value=user@example.com
```

Confirm:
```bash
aws cognito-idp confirm-sign-up \
  --client-id CLIENT_ID \
  --username user@example.com \
  --confirmation-code 123456
```

Sign in:
```bash
aws cognito-idp initiate-auth \
  --client-id CLIENT_ID \
  --auth-flow USER_SRP_AUTH \
  --auth-parameters USERNAME=user@example.com,SRP_A=...
```

## Hosted UI
Access at: `https://DOMAIN.auth.REGION.amazoncognito.com/login?client_id=CLIENT_ID&response_type=code&redirect_uri=REDIRECT_URI`

## Best Practices
- Enable MFA for production
- Use advanced security features
- Implement account recovery
- Set strong password policies
- Monitor sign-in attempts
- Use groups for authorization
