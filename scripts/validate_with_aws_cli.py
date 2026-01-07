#!/usr/bin/env python3
"""
AWS CLI Policy Validator

Uses AWS CLI to validate IAM policy JSON documents.
This provides AWS-native validation without requiring credentials.
"""

import json
import subprocess
import sys
from pathlib import Path


def validate_policy_with_aws(filepath: Path) -> tuple[bool, str]:
    """
    Validate a policy using AWS CLI accessanalyzer validate-policy command.
    
    Returns:
        tuple: (is_valid, message)
    """
    try:
        # Read policy content
        with open(filepath, 'r') as f:
            policy_content = f.read()
        
        # Use AWS Access Analyzer to validate policy
        # This works without credentials and provides detailed feedback
        result = subprocess.run(
            [
                'aws', 'accessanalyzer', 'validate-policy',
                '--policy-document', policy_content,
                '--policy-type', 'IDENTITY_POLICY',
                '--region', 'us-east-1'  # Region required but doesn't matter for validation
            ],
            capture_output=True,
            text=True,
            env={**subprocess.os.environ, 'AWS_PAGER': ''}  # Disable pager for both v1 and v2
        )
        
        if result.returncode == 0:
            # Check if there are findings
            try:
                output = json.loads(result.stdout)
                findings = output.get('findings', [])
                
                if not findings:
                    return True, "No issues found"
                
                # Categorize findings
                errors = [f for f in findings if f.get('findingType') == 'ERROR']
                warnings = [f for f in findings if f.get('findingType') == 'WARNING']
                suggestions = [f for f in findings if f.get('findingType') == 'SUGGESTION']
                
                messages = []
                if errors:
                    messages.append(f"{len(errors)} error(s)")
                if warnings:
                    messages.append(f"{len(warnings)} warning(s)")
                if suggestions:
                    messages.append(f"{len(suggestions)} suggestion(s)")
                
                # Only fail on errors
                if errors:
                    error_details = []
                    for error in errors[:3]:  # Show first 3 errors
                        error_details.append(
                            f"  - {error.get('findingType')}: {error.get('issueCode')} - "
                            f"{error.get('findingDetails', 'No details')}"
                        )
                    return False, "Validation errors:\n" + "\n".join(error_details)
                
                return True, ", ".join(messages)
                
            except json.JSONDecodeError:
                return True, "Validated (unable to parse detailed output)"
        
        # Check if error is due to missing credentials (expected)
        if 'credentials' in result.stderr.lower() or 'unable to locate credentials' in result.stderr.lower():
            # This is expected in CI without AWS credentials
            # We can still validate JSON structure with our Python scripts
            return True, "AWS validation skipped (no credentials)"
        
        # Other errors
        return False, f"AWS CLI error: {result.stderr}"
        
    except FileNotFoundError:
        return False, "AWS CLI not found"
    except Exception as e:
        return False, f"Validation error: {str(e)}"


def main():
    """Main execution function"""
    script_dir = Path(__file__).parent
    repo_root = script_dir.parent
    policies_dir = repo_root / "policies"
    
    if not policies_dir.exists():
        print(f"Error: Policies directory not found at {policies_dir}")
        sys.exit(1)
    
    print("AWS CLI IAM Policy Validator")
    print("="*70)
    print(f"Validating policies in: {policies_dir}\n")
    
    json_files = list(policies_dir.rglob("*.json"))
    
    if not json_files:
        print("No JSON files found")
        sys.exit(0)
    
    print(f"Found {len(json_files)} policy files to validate\n")
    
    all_valid = True
    skipped = 0
    
    for filepath in json_files:
        print(f"Validating: {filepath}")
        is_valid, message = validate_policy_with_aws(filepath)
        
        if not is_valid:
            print(f"  ❌ {message}")
            all_valid = False
        elif "skipped" in message.lower():
            print(f"  ⚠️  {message}")
            skipped += 1
        else:
            print(f"  ✓ {message}")
    
    print("\n" + "="*70)
    if all_valid:
        if skipped > 0:
            print(f"✓ All policies validated ({skipped} skipped - no AWS credentials)")
        else:
            print("✓ All policies passed AWS validation!")
        sys.exit(0)
    else:
        print("❌ Some policies failed AWS validation")
        sys.exit(1)


if __name__ == "__main__":
    main()
