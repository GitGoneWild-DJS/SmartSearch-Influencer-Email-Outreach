# 🔐 IMPORTANT: Read This Before Committing!

## ⚠️ SECURITY CRITICAL CHECKLIST

Before you run `git add` or `git commit`, please verify:

### ✅ 1. No Secrets in Code
```bash
# Run security check
python security_check.py

# Manual verification
git diff
```

**Check for:**
- ❌ Hardcoded passwords
- ❌ API keys in code
- ❌ Secret tokens
- ❌ Database credentials
- ❌ Private keys

### ✅ 2. .env File Not Tracked
```bash
# This should NOT show .env
git status

# If .env appears, remove it:
git rm --cached .env
```

### ✅ 3. Database Files Excluded
```bash
# These should NOT appear in git status:
# - instance/*.db
# - *.sqlite
# - *.sqlite3

# If they appear:
git rm --cached instance/*.db
```

### ✅ 4. Verify .gitignore
Check that `.gitignore` includes:
- `.env`
- `instance/*.db`
- `__pycache__/`
- `*.pyc`

### ✅ 5. Review Staged Files
```bash
# See what will be committed
git diff --staged

# See list of files
git status
```

## 🚨 IF YOU SEE SECRETS

### Already staged?
```bash
git reset HEAD <file-with-secret>
```

### Already committed but not pushed?
```bash
git reset --soft HEAD~1
# Fix the file, then recommit
```

### Already pushed?
1. **CHANGE THE EXPOSED SECRET IMMEDIATELY**
2. Consider the credential compromised
3. Use `git-filter-repo` or BFG to clean history
4. Force push (⚠️ rewrites history)

## 📋 Safe Commit Process

```bash
# 1. Check for secrets
python security_check.py

# 2. Review changes
git status
git diff

# 3. Stage files (not .env!)
git add .

# 4. Verify what's staged
git status

# 5. Commit
git commit -m "Your descriptive message"

# 6. Push
git push origin main
```

## 🛡️ Protection Tools

### Install Git Hooks
```bash
# Copy pre-commit hook
copy .github\hooks\pre-commit .git\hooks\pre-commit   # Windows
# cp .github/hooks/pre-commit .git/hooks/pre-commit   # macOS/Linux
# chmod +x .git/hooks/pre-commit                      # macOS/Linux
```

### Use git-secrets
```bash
pip install detect-secrets
detect-secrets scan
```

## ❌ NEVER COMMIT

- `.env` - Your actual environment variables
- `instance/*.db` - Database files with data
- `*.key`, `*.pem` - Private keys
- `secrets/` - Any secrets directory
- Backup files with sensitive data
- Configuration files with credentials

## ✅ SAFE TO COMMIT

- `.env.example` - Template without actual secrets
- `*.py` files (if no hardcoded secrets)
- `*.html`, `*.css`, `*.js` files
- Documentation files
- `.gitignore`
- `requirements.txt`

## 🔍 Quick Security Scan

```bash
# Check all files for potential secrets
git grep -i "password\|secret\|api_key\|token" -- "*.py" "*.js"

# This should return NO matches with actual values
```

## 📚 Resources

- [.github/SECURITY_CHECKLIST.md](.github/SECURITY_CHECKLIST.md) - Detailed security checklist
- [SECURITY.md](SECURITY.md) - Security policy and best practices
- [.env.example](.env.example) - Template for environment variables

## 🆘 Need Help?

If you're unsure about anything:
1. **DON'T COMMIT** - better safe than sorry
2. Review the security documentation
3. Open an issue (without posting secrets!)
4. Ask for help from maintainers

---

**Remember: Once in git history = compromised forever!**
**Better to delay a commit than expose secrets.**

---

## Quick Reference

```bash
# ✅ Safe commit workflow
python security_check.py && git status && git add . && git status && git commit -m "message"

# ❌ What NOT to do
git add . && git commit -m "quick fix"  # Too fast, no checks!
git add -A  # Without checking what's included
git commit --no-verify  # Bypasses safety checks
```
