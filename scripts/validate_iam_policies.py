#!/usr/bin/env python3
"""
IAM Policy Structure Validator

This script validates that IAM policy JSON files conform to the AWS IAM policy structure.
It checks for required fields, valid values, and proper formatting.
"""

import json
import os
import sys
from pathlib import Path
from typing import Dict, List, Any


class IAMPolicyValidator:
    """Validator for AWS IAM policies"""
    
    VALID_EFFECTS = ["Allow", "Deny"]
    REQUIRED_STATEMENT_FIELDS = ["Effect"]
    VALID_VERSIONS = ["2012-10-17", "2008-10-17"]
    
    def __init__(self):
        self.errors = []
        self.warnings = []
    
    def validate_policy(self, policy: Dict[str, Any], filepath: str) -> bool:
        """Validate a single IAM policy document"""
        is_valid = True
        
        # Check Version field
        if "Version" not in policy:
            self.errors.append(f"{filepath}: Missing 'Version' field")
            is_valid = False
        elif policy["Version"] not in self.VALID_VERSIONS:
            self.errors.append(
                f"{filepath}: Invalid Version '{policy['Version']}'. "
                f"Must be one of {self.VALID_VERSIONS}"
            )
            is_valid = False
        
        # Check Statement field
        if "Statement" not in policy:
            self.errors.append(f"{filepath}: Missing 'Statement' field")
            return False
        
        if not isinstance(policy["Statement"], list):
            self.errors.append(f"{filepath}: 'Statement' must be a list")
            return False
        
        if len(policy["Statement"]) == 0:
            self.errors.append(f"{filepath}: 'Statement' list is empty")
            return False
        
        # Validate each statement
        for idx, statement in enumerate(policy["Statement"]):
            if not self.validate_statement(statement, filepath, idx):
                is_valid = False
        
        return is_valid
    
    def validate_statement(
        self, statement: Dict[str, Any], filepath: str, idx: int
    ) -> bool:
        """Validate a single statement within a policy"""
        is_valid = True
        stmt_ref = f"{filepath}: Statement[{idx}]"
        
        # Check required fields
        for field in self.REQUIRED_STATEMENT_FIELDS:
            if field not in statement:
                self.errors.append(f"{stmt_ref}: Missing required field '{field}'")
                is_valid = False
        
        # Validate Effect
        if "Effect" in statement:
            if statement["Effect"] not in self.VALID_EFFECTS:
                self.errors.append(
                    f"{stmt_ref}: Invalid Effect '{statement['Effect']}'. "
                    f"Must be one of {self.VALID_EFFECTS}"
                )
                is_valid = False
        
        # Check for Action or NotAction
        has_action = "Action" in statement or "NotAction" in statement
        if not has_action:
            self.errors.append(
                f"{stmt_ref}: Must have either 'Action' or 'NotAction'"
            )
            is_valid = False
        
        # Check for Resource or NotResource (not required for some statements)
        has_resource = "Resource" in statement or "NotResource" in statement
        if not has_resource:
            self.warnings.append(
                f"{stmt_ref}: No 'Resource' or 'NotResource' specified. "
                "Using '*' for resource can be overly permissive."
            )
        
        # Validate Sid if present
        if "Sid" in statement:
            sid = statement["Sid"]
            if not isinstance(sid, str):
                self.errors.append(f"{stmt_ref}: 'Sid' must be a string")
                is_valid = False
            elif not sid:
                self.warnings.append(f"{stmt_ref}: 'Sid' is empty")
        
        return is_valid
    
    def validate_file(self, filepath: Path) -> bool:
        """Validate a single JSON file"""
        try:
            with open(filepath, 'r') as f:
                policy = json.load(f)
            
            return self.validate_policy(policy, str(filepath))
        
        except json.JSONDecodeError as e:
            self.errors.append(f"{filepath}: JSON decode error: {e}")
            return False
        except Exception as e:
            self.errors.append(f"{filepath}: Error reading file: {e}")
            return False
    
    def validate_directory(self, directory: Path) -> bool:
        """Validate all JSON files in a directory"""
        all_valid = True
        json_files = list(directory.rglob("*.json"))
        
        if not json_files:
            print(f"No JSON files found in {directory}")
            return True
        
        print(f"Found {len(json_files)} policy files to validate\n")
        
        for filepath in json_files:
            print(f"Validating: {filepath}")
            if not self.validate_file(filepath):
                all_valid = False
            else:
                print(f"  ✓ Valid policy structure")
        
        return all_valid
    
    def print_summary(self):
        """Print validation summary"""
        print("\n" + "="*70)
        print("VALIDATION SUMMARY")
        print("="*70)
        
        if self.errors:
            print(f"\n❌ ERRORS ({len(self.errors)}):")
            for error in self.errors:
                print(f"  - {error}")
        
        if self.warnings:
            print(f"\n⚠️  WARNINGS ({len(self.warnings)}):")
            for warning in self.warnings:
                print(f"  - {warning}")
        
        if not self.errors and not self.warnings:
            print("\n✓ All policies are valid with no warnings!")
        elif not self.errors:
            print("\n✓ All policies are structurally valid (warnings present)")
        else:
            print(f"\n❌ Validation failed with {len(self.errors)} error(s)")


def main():
    """Main execution function"""
    # Get the policies directory
    script_dir = Path(__file__).parent
    repo_root = script_dir.parent
    policies_dir = repo_root / "policies"
    
    if not policies_dir.exists():
        print(f"Error: Policies directory not found at {policies_dir}")
        sys.exit(1)
    
    print("AWS IAM Policy Structure Validator")
    print("="*70)
    print(f"Validating policies in: {policies_dir}\n")
    
    validator = IAMPolicyValidator()
    is_valid = validator.validate_directory(policies_dir)
    validator.print_summary()
    
    # Exit with appropriate code
    sys.exit(0 if is_valid else 1)


if __name__ == "__main__":
    main()
