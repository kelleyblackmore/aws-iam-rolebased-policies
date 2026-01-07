# Contributing to AWS IAM Role-Based Policies

Thank you for your interest in contributing to this IAM policy catalog. This document provides guidelines for contributing new policies or improvements.

## How to Contribute

### Adding New Policies

1. **Identify the role category**
   - Determine which role folder your policy belongs to
   - Create a new folder if needed for a new role category

2. **Create the policy file**
   - Use descriptive naming: `<service>-<purpose>.json`
   - Follow AWS IAM policy JSON structure
   - Include all required fields

3. **Policy Requirements**
   - Must include `Version` field (use "2012-10-17")
   - Must include `Statement` array with at least one statement
   - Each statement must have:
     - `Effect`: "Allow" or "Deny"
     - `Action` or `NotAction`
     - `Resource` or `NotResource` (recommended)
   - Each statement should have:
     - `Sid`: Descriptive statement identifier
     - `Condition`: When appropriate for additional restrictions

4. **Test your policy**
   ```bash
   # Validate JSON syntax
   jq empty your-policy.json
   
   # Run structure validation
   python3 scripts/validate_iam_policies.py
   
   # Check best practices
   python3 scripts/check_policy_best_practices.py
   ```

### Policy Best Practices

#### DO

- Use specific actions instead of wildcards when possible
- Specify resource ARNs instead of using "*"
- Add conditions to further restrict access
- Include descriptive Sid values
- Follow principle of least privilege
- Add comments in your PR explaining the use case
- Test policies in a non-production environment first

#### DON'T

- Use `"Action": "*"` unless absolutely necessary
- Use `"Resource": "*"` with Allow effect without conditions
- Include account-specific ARNs (use patterns instead)
- Omit the Sid field
- Add overly permissive policies without documentation

### Example Policy Template

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "DescriptiveActionName",
      "Effect": "Allow",
      "Action": [
        "service:SpecificAction1",
        "service:SpecificAction2"
      ],
      "Resource": "arn:aws:service:region:account:resource/resource-name",
      "Condition": {
        "StringEquals": {
          "aws:RequestedRegion": ["us-east-1", "us-west-2"]
        }
      }
    }
  ]
}
```

### Pull Request Process

1. **Fork the repository**
   ```bash
   git clone https://github.com/kelleyblackmore/aws-iam-rolebased-policies.git
   cd aws-iam-rolebased-policies
   git checkout -b feature/add-policy-name
   ```

2. **Make your changes**
   - Add or modify policy files
   - Update README.md if adding new categories
   - Ensure validation passes

3. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add [service] policy for [role] role"
   ```

4. **Push and create PR**
   ```bash
   git push origin feature/add-policy-name
   ```
   - Create a pull request with a clear description
   - Explain the use case and why the policy is needed
   - Reference any related issues

5. **PR Review**
   - Automated validation will run
   - Maintainers will review for security and best practices
   - Address any feedback
   - Once approved, your PR will be merged

### Reporting Issues

If you find security issues or overly permissive policies:

1. Open a GitHub issue
2. Describe the policy and concern
3. Suggest improvements if possible
4. Do not exploit any discovered vulnerabilities

### Code of Conduct

- Be respectful and constructive
- Focus on the security and functionality of policies
- Help others learn AWS IAM best practices
- Follow the principle of least privilege

## Additional Resources

- [Main Documentation](README.md)
- [AWS IAM Documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/)
- [AWS Policy Generator](https://awspolicygen.s3.amazonaws.com/policygen.html)

## License

By contributing, you agree that your contributions will be made available under the same terms as the rest of the repository.
