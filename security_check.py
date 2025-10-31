#!/usr/bin/env python3
"""
Pre-commit security check script
This script checks for common security issues before allowing a commit
"""

import re
import sys
import os
from pathlib import Path

# Patterns that might indicate secrets
SECRET_PATTERNS = [
    (r'SECRET_KEY\s*=\s*["\'](?!.*getenv|.*environ)([^"\']{8,})["\']', 'Hardcoded SECRET_KEY'),
    (r'password\s*=\s*["\'](?!.*\$|.*getenv|.*environ)([^"\']+)["\']', 'Hardcoded password'),
    (r'api[_-]?key\s*=\s*["\'](?!.*getenv|.*environ)([^"\']{16,})["\']', 'Hardcoded API key'),
    (r'token\s*=\s*["\'](?!.*getenv|.*environ)([^"\']{16,})["\']', 'Hardcoded token'),
    (r'aws[_-]?secret[_-]?access[_-]?key\s*=\s*["\']([^"\']+)["\']', 'AWS Secret Key'),
    (r'AKIA[0-9A-Z]{16}', 'AWS Access Key'),
    (r'sk-[a-zA-Z0-9]{32,}', 'OpenAI API Key'),
    (r'ghp_[a-zA-Z0-9]{36,}', 'GitHub Personal Access Token'),
]

# Files to always block
BLOCKED_FILES = [
    '.env',
    'secrets.py',
    'credentials.json',
    '*.pem',
    '*.key',
    '*.p12',
]

# Directories to skip
SKIP_DIRS = {'.git', '__pycache__', 'venv', '.venv', 'node_modules'}

def check_file_for_secrets(filepath):
    """Check a file for potential secrets"""
    issues = []
    
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            
        for pattern, description in SECRET_PATTERNS:
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                line_num = content[:match.start()].count('\n') + 1
                issues.append({
                    'file': filepath,
                    'line': line_num,
                    'description': description,
                    'pattern': pattern
                })
    except Exception as e:
        print(f"Warning: Could not scan {filepath}: {e}")
    
    return issues

def check_blocked_files(files):
    """Check if any blocked files are being committed"""
    blocked = []
    for file in files:
        filename = os.path.basename(file)
        for pattern in BLOCKED_FILES:
            if pattern.startswith('*'):
                if filename.endswith(pattern[1:]):
                    blocked.append(file)
            elif filename == pattern:
                blocked.append(file)
    return blocked

def get_staged_files():
    """Get list of files staged for commit"""
    import subprocess
    try:
        result = subprocess.run(
            ['git', 'diff', '--cached', '--name-only'],
            capture_output=True,
            text=True,
            check=True
        )
        return [f for f in result.stdout.strip().split('\n') if f]
    except:
        # Fallback: scan all Python files
        files = []
        for ext in ['.py', '.js', '.env.example', '.html']:
            files.extend(Path('.').rglob(f'*{ext}'))
        return [str(f) for f in files]

def main():
    """Main security check function"""
    print("🔒 Running security checks...")
    
    staged_files = get_staged_files()
    
    if not staged_files:
        print("✅ No files to check")
        return 0
    
    # Check for blocked files
    blocked = check_blocked_files(staged_files)
    if blocked:
        print("\n❌ BLOCKED FILES DETECTED:")
        for file in blocked:
            print(f"   - {file}")
        print("\n⚠️  These files should NEVER be committed!")
        print("   Remove them from staging with: git reset HEAD <file>")
        return 1
    
    # Check for secrets in files
    all_issues = []
    for file in staged_files:
        if not os.path.exists(file):
            continue
            
        # Skip non-text files and certain extensions
        if file.endswith(('.png', '.jpg', '.jpeg', '.gif', '.ico', '.db', '.sqlite')):
            continue
            
        issues = check_file_for_secrets(file)
        all_issues.extend(issues)
    
    if all_issues:
        print("\n❌ POTENTIAL SECRETS DETECTED:")
        for issue in all_issues:
            print(f"\n   File: {issue['file']}")
            print(f"   Line: {issue['line']}")
            print(f"   Issue: {issue['description']}")
        
        print("\n⚠️  Please review these findings and:")
        print("   1. Use environment variables instead of hardcoded values")
        print("   2. Load secrets from .env file using os.getenv()")
        print("   3. Never commit actual secret values")
        return 1
    
    print("✅ Security checks passed!")
    return 0

if __name__ == '__main__':
    sys.exit(main())
