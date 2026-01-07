#!/usr/bin/env python3
"""
IAM Policy Best Practices Checker

This script checks IAM policies against AWS best practices and security guidelines.
It identifies potential security issues and recommends improvements.
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Any, Tuple


class BestPracticesChecker:
    """Checker for IAM policy best practices"""
    
    def __init__(self):
        self.findings = []
        self.info = []
    
    def check_wildcard_actions(
        self, statement: Dict[str, Any], filepath: str, idx: int
    ) -> None:
        """Check for overly broad wildcard actions"""
        stmt_ref = f"{filepath}: Statement[{idx}]"
        
        actions = statement.get("Action", [])
        if isinstance(actions, str):
            actions = [actions]
        
        for action in actions:
            # Check for full wildcard
            if action == "*":
                self.findings.append(
                    f"{stmt_ref}: Uses '*' for Action. "
                    "This grants all permissions and should be avoided."
                )
            # Check for service-level wildcards
            elif action.endswith(":*"):
                service = action.split(":")[0]
                self.info.append(
                    f"{stmt_ref}: Uses '{action}' granting all actions for {service}. "
                    "Consider limiting to specific actions if possible."
                )
    
    def check_wildcard_resources(
        self, statement: Dict[str, Any], filepath: str, idx: int
    ) -> None:
        """Check for overly broad wildcard resources"""
        stmt_ref = f"{filepath}: Statement[{idx}]"
        
        resources = statement.get("Resource", [])
        if isinstance(resources, str):
            resources = [resources]
        
        for resource in resources:
            if resource == "*":
                effect = statement.get("Effect", "")
                if effect == "Allow":
                    self.findings.append(
                        f"{stmt_ref}: Uses '*' for Resource with Allow effect. "
                        "Consider limiting to specific resources when possible."
                    )
    
    def check_missing_conditions(
        self, statement: Dict[str, Any], filepath: str, idx: int
    ) -> None:
        """Check for statements that might benefit from conditions"""
        stmt_ref = f"{filepath}: Statement[{idx}]"
        
        # Skip if conditions are present
        if "Condition" in statement:
            return
        
        actions = statement.get("Action", [])
        if isinstance(actions, str):
            actions = [actions]
        
        resources = statement.get("Resource", [])
        if isinstance(resources, str):
            resources = [resources]
        
        # Check if using wildcards without conditions
        has_wildcard_action = any("*" in action for action in actions)
        has_wildcard_resource = any(resource == "*" for resource in resources)
        
        if has_wildcard_action or has_wildcard_resource:
            self.info.append(
                f"{stmt_ref}: No Condition specified with broad permissions. "
                "Consider adding conditions to restrict access further."
            )
    
    def check_principal_usage(
        self, statement: Dict[str, Any], filepath: str, idx: int
    ) -> None:
        """Check for Principal field (not typically used in identity-based policies)"""
        stmt_ref = f"{filepath}: Statement[{idx}]"
        
        if "Principal" in statement:
            self.findings.append(
                f"{stmt_ref}: Contains 'Principal' field. "
                "This is for resource-based policies, not identity-based policies."
            )
    
    def check_policy_size(self, policy: Dict[str, Any], filepath: str) -> None:
        """Check if policy is approaching size limits"""
        policy_json = json.dumps(policy)
        size = len(policy_json.encode('utf-8'))
        
        # AWS limits: 6,144 characters for managed policies, 10,240 for inline
        if size > 5000:
            self.info.append(
                f"{filepath}: Policy size is {size} bytes. "
                "Consider splitting if approaching 6,144 bytes (managed) or 10,240 bytes (inline)."
            )
    
    def check_statement_sid(
        self, statement: Dict[str, Any], filepath: str, idx: int
    ) -> None:
        """Check if statements have descriptive Sid values"""
        stmt_ref = f"{filepath}: Statement[{idx}]"
        
        if "Sid" not in statement:
            self.info.append(
                f"{stmt_ref}: No 'Sid' specified. "
                "Adding descriptive Sids improves policy readability."
            )
    
    def check_deny_statements(
        self, statement: Dict[str, Any], filepath: str, idx: int
    ) -> None:
        """Provide info about Deny statements"""
        stmt_ref = f"{filepath}: Statement[{idx}]"
        
        if statement.get("Effect") == "Deny":
            self.info.append(
                f"{stmt_ref}: Uses 'Deny' effect. "
                "Ensure this is intentional as Deny always overrides Allow."
            )
    
    def check_sensitive_actions(
        self, statement: Dict[str, Any], filepath: str, idx: int
    ) -> None:
        """Check for sensitive IAM actions"""
        stmt_ref = f"{filepath}: Statement[{idx}]"
        
        sensitive_patterns = [
            r"iam:.*Policy",
            r"iam:.*Role",
            r"iam:.*User",
            r"iam:PassRole",
            r"sts:AssumeRole",
            r".*:Delete.*",
            r".*:Terminate.*"
        ]
        
        actions = statement.get("Action", [])
        if isinstance(actions, str):
            actions = [actions]
        
        for action in actions:
            for pattern in sensitive_patterns:
                if re.match(pattern, action, re.IGNORECASE):
                    self.info.append(
                        f"{stmt_ref}: Contains sensitive action '{action}'. "
                        "Ensure appropriate conditions and resources are specified."
                    )
                    break
    
    def check_policy(self, policy: Dict[str, Any], filepath: str) -> None:
        """Check a policy against best practices"""
        # Check overall policy size
        self.check_policy_size(policy, filepath)
        
        # Check each statement
        statements = policy.get("Statement", [])
        for idx, statement in enumerate(statements):
            self.check_wildcard_actions(statement, filepath, idx)
            self.check_wildcard_resources(statement, filepath, idx)
            self.check_missing_conditions(statement, filepath, idx)
            self.check_principal_usage(statement, filepath, idx)
            self.check_statement_sid(statement, filepath, idx)
            self.check_deny_statements(statement, filepath, idx)
            self.check_sensitive_actions(statement, filepath, idx)
    
    def check_file(self, filepath: Path) -> bool:
        """Check a single policy file"""
        try:
            with open(filepath, 'r') as f:
                policy = json.load(f)
            
            self.check_policy(policy, str(filepath))
            return True
        
        except Exception as e:
            self.findings.append(f"{filepath}: Error reading file: {e}")
            return False
    
    def check_directory(self, directory: Path) -> bool:
        """Check all policies in a directory"""
        json_files = list(directory.rglob("*.json"))
        
        if not json_files:
            print(f"No JSON files found in {directory}")
            return True
        
        print(f"Checking {len(json_files)} policy files for best practices\n")
        
        for filepath in json_files:
            print(f"Checking: {filepath}")
            self.check_file(filepath)
            print(f"  ✓ Checked")
        
        return True
    
    def print_summary(self):
        """Print best practices check summary"""
        print("\n" + "="*70)
        print("BEST PRACTICES CHECK SUMMARY")
        print("="*70)
        
        if self.findings:
            print(f"\n⚠️  FINDINGS ({len(self.findings)}):")
            print("These items may present security concerns:\n")
            for finding in self.findings:
                print(f"  - {finding}")
        
        if self.info:
            print(f"\nℹ️  INFORMATIONAL ({len(self.info)}):")
            print("These are suggestions for improvement:\n")
            for info in self.info:
                print(f"  - {info}")
        
        if not self.findings and not self.info:
            print("\n✓ All policies follow best practices!")
        elif not self.findings:
            print("\n✓ No security concerns found (informational items present)")
        else:
            print(f"\n⚠️  Found {len(self.findings)} item(s) to review")


def main():
    """Main execution function"""
    script_dir = Path(__file__).parent
    repo_root = script_dir.parent
    policies_dir = repo_root / "policies"
    
    if not policies_dir.exists():
        print(f"Error: Policies directory not found at {policies_dir}")
        return 1
    
    print("AWS IAM Policy Best Practices Checker")
    print("="*70)
    print(f"Checking policies in: {policies_dir}\n")
    
    checker = BestPracticesChecker()
    checker.check_directory(policies_dir)
    checker.print_summary()
    
    return 0


if __name__ == "__main__":
    exit(main())
