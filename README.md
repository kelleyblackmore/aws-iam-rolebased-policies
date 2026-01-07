# AWS IAM Role-Based Policies Catalog

A comprehensive catalog of AWS IAM policies organized by common organizational roles. This repository provides ready-to-use, production-grade IAM policies that follow AWS best practices and the principle of least privilege.

## Overview

This repository contains a curated collection of IAM policies for common roles within an organization. Each policy is designed to provide appropriate access for specific job functions while maintaining security best practices.

## Repository Structure

```
aws-iam-rolebased-policies/
├── policies/
│   ├── developer/           # Development team policies
│   ├── devops/              # DevOps and infrastructure policies
│   ├── data-analyst/        # Data analytics and BI policies
│   ├── security-admin/      # Security and compliance policies
│   ├── database-admin/      # Database administration policies
│   ├── ml-engineer/         # Machine learning and AI policies
│   ├── network-admin/       # Network infrastructure policies
│   ├── billing-admin/       # Billing and cost management policies
│   ├── support/             # Help desk and support policies
│   ├── compliance-auditor/  # Compliance and audit policies
│   └── read-only/           # Read-only access policies
├── scripts/
│   ├── validate_iam_policies.py
│   ├── validate_with_aws_cli.py
│   └── check_policy_best_practices.py
└── .github/
    └── workflows/
        └── validate-policies.yml
```

## Policy Categories

### Developer Policies (6 policies)
- **ec2-development.json**: EC2 instance management for development environments
- **s3-development.json**: S3 bucket access for development workloads
- **lambda-development.json**: Lambda function development and deployment
- **dynamodb-development.json**: DynamoDB table access for development
- **cloudwatch-logs.json**: CloudWatch Logs read access for debugging
- **rds-readonly.json**: RDS read-only access for database inspection

### DevOps Policies (4 policies)
- **full-devops-access.json**: Comprehensive infrastructure management access
- **cicd-pipeline.json**: CI/CD pipeline and deployment automation
- **eks-management.json**: Kubernetes EKS cluster management
- **monitoring-observability.json**: CloudWatch, X-Ray, and observability tools

### Data Analyst Policies (4 policies)
- **athena-access.json**: Amazon Athena query and data lake access
- **quicksight-access.json**: QuickSight dashboard and visualization access
- **redshift-access.json**: Redshift data warehouse query access
- **emr-access.json**: EMR cluster and notebook access

### Database Admin Policies (2 policies)
- **rds-management.json**: RDS instance and database management
- **dynamodb-management.json**: DynamoDB table administration

### Machine Learning Engineer Policies (2 policies)
- **sagemaker-full.json**: SageMaker full access for ML development
- **bedrock-access.json**: Amazon Bedrock for generative AI

### Security Admin Policies (3 policies)
- **security-audit.json**: Security auditing and compliance monitoring
- **security-management.json**: Security service management and configuration
- **waf-management.json**: WAF and Shield DDoS protection

### Network Admin Policies (2 policies)
- **vpc-management.json**: VPC, networking, and connectivity management
- **api-gateway-management.json**: API Gateway and routing configuration

### Billing Admin Policies (1 policy)
- **billing-management.json**: Billing, cost management, and budgets

### Support/Help Desk Policies (1 policy)
- **helpdesk-access.json**: Limited access for user support and troubleshooting

### Compliance Auditor Policies (1 policy)
- **compliance-readonly.json**: Comprehensive compliance and audit read access

### Read-Only Policies (1 policy)
- **readonly-access.json**: Comprehensive read-only access across AWS services

## Usage

### Using Policies in Your AWS Account

1. **Clone this repository**:
   ```bash
   git clone https://github.com/kelleyblackmore/aws-iam-rolebased-policies.git
   cd aws-iam-rolebased-policies
   ```

2. **Review and customize policies** for your organization's needs

3. **Create IAM policy using AWS CLI**:
   ```bash
   aws iam create-policy \
     --policy-name DeveloperEC2Access \
     --policy-document file://policies/developer/ec2-development.json
   ```

4. **Attach policy to a role**:
   ```bash
   aws iam attach-role-policy \
     --role-name DeveloperRole \
     --policy-arn arn:aws:iam::ACCOUNT_ID:policy/DeveloperEC2Access
   ```

### Using AWS Console

1. Navigate to IAM → Policies → Create Policy
2. Select JSON tab
3. Copy the policy content from this repository
4. Review and create the policy
5. Attach to users, groups, or roles as needed

## Validation

This repository includes automated validation to ensure all policies are valid and follow best practices.

### GitHub Actions

All policies are automatically validated on push and pull requests using GitHub Actions. The workflow checks:

- JSON syntax validity (using `jq`)
- AWS CLI policy validation
- IAM policy structure compliance
- Best practices and security recommendations

### Local Validation

Run validation scripts locally:

```bash
# Validate JSON syntax
find policies -name "*.json" -exec jq empty {} \;

# Validate with AWS CLI (requires AWS CLI installed)
python3 scripts/validate_with_aws_cli.py

# Validate policy structure
python3 scripts/validate_iam_policies.py

# Check best practices
python3 scripts/check_policy_best_practices.py
```

### Requirements

- Python 3.11+
- `jq` (for JSON validation)
- AWS CLI (for AWS-native policy validation)
- `boto3` (Python AWS SDK)

## Customization

These policies are templates and should be customized for your organization:

1. **Replace placeholder values**:
   - Account IDs
   - Resource ARNs
   - Tag keys and values
   - Region restrictions

2. **Adjust permissions** based on your security requirements

3. **Add conditions** to further restrict access based on:
   - IP address ranges
   - MFA requirements
   - Time-based access
   - Resource tags

## Best Practices

- **Principle of Least Privilege**: Grant only the permissions required
- **Use Conditions**: Add conditions to further restrict access
- **Regular Reviews**: Periodically review and update policies
- **Tag Resources**: Use tags for resource-level access control
- **Enable MFA**: Require MFA for sensitive operations
- **Monitor Usage**: Use CloudTrail and Access Analyzer to monitor policy usage

## Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch
3. Add or modify policies
4. Ensure validation passes
5. Submit a pull request

All contributions must:
- Follow AWS IAM policy best practices
- Include appropriate conditions and resource restrictions
- Pass automated validation checks
- Include descriptive Statement IDs (Sid)

## Security Considerations

- These policies are templates and may grant broad permissions
- Always customize policies for your specific use case
- Review policies with your security team before deployment
- Use AWS Access Analyzer to validate policy effectiveness
- Monitor policy usage with CloudTrail and IAM Access Advisor

## Resources

- [AWS IAM Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [IAM Policy Reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html)
- [AWS Policy Generator](https://awspolicygen.s3.amazonaws.com/policygen.html)
- [IAM Policy Simulator](https://policysim.aws.amazon.com/)

## License

This repository is provided as-is for educational and reference purposes. Review and test all policies before using in production environments.

## Quick Start Guide

### Browse Available Policies

Navigate to the [policies](policies/) directory and explore by role:

- [developer/](policies/developer/) - Development team policies (6 policies)
- [devops/](policies/devops/) - DevOps and infrastructure (4 policies)
- [data-analyst/](policies/data-analyst/) - Data analytics and BI (4 policies)
- [database-admin/](policies/database-admin/) - Database administration (2 policies)
- [ml-engineer/](policies/ml-engineer/) - Machine learning and AI (2 policies)
- [security-admin/](policies/security-admin/) - Security and compliance (3 policies)
- [network-admin/](policies/network-admin/) - Network infrastructure (2 policies)
- [billing-admin/](policies/billing-admin/) - Billing and cost management (1 policy)
- [support/](policies/support/) - Help desk and support (1 policy)
- [compliance-auditor/](policies/compliance-auditor/) - Compliance and audit (1 policy)
- [read-only/](policies/read-only/) - Read-only access (1 policy)

### Deploy a Policy to AWS

#### Option A: AWS Console
1. Open [AWS IAM Console](https://console.aws.amazon.com/iam/)
2. Navigate to Policies → Create Policy
3. Click JSON tab
4. Copy policy content from this repository
5. Click "Next" and complete the wizard
6. Attach to users, groups, or roles

#### Option B: AWS CLI
```bash
# Create the policy
aws iam create-policy \
  --policy-name DeveloperEC2Access \
  --policy-document file://policies/developer/ec2-development.json \
  --description "EC2 access for development team"

# Attach to a role
aws iam attach-role-policy \
  --role-name DeveloperRole \
  --policy-arn arn:aws:iam::YOUR_ACCOUNT_ID:policy/DeveloperEC2Access

# Attach to a user
aws iam attach-user-policy \
  --user-name developer-user \
  --policy-arn arn:aws:iam::YOUR_ACCOUNT_ID:policy/DeveloperEC2Access
```

#### Option C: Terraform
```hcl
resource "aws_iam_policy" "developer_ec2" {
  name        = "DeveloperEC2Access"
  description = "EC2 access for development team"
  policy      = file("${path.module}/policies/developer/ec2-development.json")
}

resource "aws_iam_role_policy_attachment" "developer_ec2" {
  role       = aws_iam_role.developer.name
  policy_arn = aws_iam_policy.developer_ec2.arn
}
```

### Customize for Your Organization

Before deploying, customize policies:

1. **Update resource ARNs**: Replace patterns with your specific resources
2. **Adjust regions**: Update region restrictions in Conditions
3. **Add/remove actions**: Modify based on your security requirements
4. **Add conditions**: Include IP restrictions, MFA requirements, etc.

Example customization:
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "EC2DevelopmentAccess",
      "Effect": "Allow",
      "Action": ["ec2:Describe*", "ec2:StartInstances", "ec2:StopInstances"],
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "aws:RequestedRegion": ["us-east-1"]
        },
        "IpAddress": {
          "aws:SourceIp": ["203.0.113.0/24"]
        }
      }
    }
  ]
}
```

## Common Use Cases

### Use Case 1: Junior Developer Access
Combine these policies:
- [ec2-development.json](policies/developer/ec2-development.json) - Limited EC2 access
- [s3-development.json](policies/developer/s3-development.json) - Dev bucket access
- [readonly-access.json](policies/read-only/readonly-access.json) - Read-only for other services

### Use Case 2: DevOps Engineer
Combine these policies:
- [full-devops-access.json](policies/devops/full-devops-access.json) - Infrastructure management
- [cicd-pipeline.json](policies/devops/cicd-pipeline.json) - CI/CD operations

### Use Case 3: Data Analyst
Combine these policies:
- [athena-access.json](policies/data-analyst/athena-access.json) - Query data lake
- [quicksight-access.json](policies/data-analyst/quicksight-access.json) - Create dashboards

### Use Case 4: Security Auditor
Combine these policies:
- [security-audit.json](policies/security-admin/security-audit.json) - Read security configs
- [readonly-access.json](policies/read-only/readonly-access.json) - View all resources

### Use Case 5: Database Administrator
Combine these policies:
- [rds-management.json](policies/database-admin/rds-management.json) - RDS administration
- [dynamodb-management.json](policies/database-admin/dynamodb-management.json) - DynamoDB administration

### Use Case 6: ML Engineer
Combine these policies:
- [sagemaker-full.json](policies/ml-engineer/sagemaker-full.json) - SageMaker development
- [bedrock-access.json](policies/ml-engineer/bedrock-access.json) - Generative AI with Bedrock

### Use Case 7: Support Engineer
Use this policy:
- [helpdesk-access.json](policies/support/helpdesk-access.json) - User support with limited access

## Testing Policies

### Before Deployment

1. **Use IAM Policy Simulator**
   - Visit [IAM Policy Simulator](https://policysim.aws.amazon.com/)
   - Test your policy against specific actions and resources

2. **Test in Non-Production**
   - Create test role/user in dev account
   - Attach policy and verify expected access
   - Check CloudTrail for any unexpected denials

3. **Validate with AWS CLI**
   ```bash
   # Validate policy syntax and structure
   aws accessanalyzer validate-policy \
     --policy-document file://policies/developer/ec2-development.json \
     --policy-type IDENTITY_POLICY
   ```

## Troubleshooting

### Policy Not Working
1. Check CloudTrail for access denied errors
2. Verify resource ARNs match your resources
3. Check for SCPs or permission boundaries
4. Ensure conditions are met (region, IP, MFA, etc.)

### Validation Errors
```bash
# Get detailed error information
python3 scripts/validate_iam_policies.py 2>&1 | grep ERROR

# Check specific file
jq . policies/your-policy.json
```

### GitHub Action Failing
1. Check workflow run details in Actions tab
2. Review validation output
3. Fix errors and push again
4. Re-run workflow if needed

## Policy Count by Role

| Role Category        | Number of Policies | Description                          |
|----------------------|--------------------|--------------------------------------|
| Developer            | 6                  | Development environment access       |
| DevOps               | 4                  | Infrastructure and CI/CD             |
| Data Analyst         | 4                  | Data analytics and BI tools          |
| Database Admin       | 2                  | Database administration              |
| ML Engineer          | 2                  | Machine learning and AI              |
| Security Admin       | 3                  | Security monitoring and management   |
| Network Admin        | 2                  | Network infrastructure               |
| Billing Admin        | 1                  | Cost management                      |
| Support/Help Desk    | 1                  | User support and troubleshooting     |
| Compliance Auditor   | 1                  | Compliance and audit                 |
| Read-Only            | 1                  | View-only access                     |
| **Total**            | **27**             | **Total policies in catalog**        |

## Feedback

Issues and feedback are welcome through GitHub Issues.