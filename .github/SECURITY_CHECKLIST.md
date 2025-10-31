# 🔒 SECURITY CRITICAL - READ BEFORE COMMITTING

## ⚠️ NEVER COMMIT THESE TO GIT:

1. `.env` file - Contains your actual secrets
2. `instance/*.db` - Database files with user data
3. Any files with actual API keys, passwords, or tokens
4. Private keys, certificates, or credential files

## ✅ BEFORE YOUR FIRST COMMIT:

### 1. Verify .gitignore is working
```bash
git status
```
Make sure `.env` and `instance/*.db` are NOT listed

### 2. Check for secrets in files
```bash
# Search for potential secrets
git grep -i "password\|secret\|api_key\|token" -- "*.py" "*.js" "*.html"
```

### 3. Generate a secure SECRET_KEY
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```
Add this to your `.env` file (NOT to app.py)

### 4. Change default credentials
Update `DEMO_USERNAME` and `DEMO_PASSWORD` in your `.env` file

### 5. Review files to be committed
```bash
git add -A --dry-run
```

## 🚨 IF YOU ACCIDENTALLY COMMITTED SECRETS:

### Option 1: If not yet pushed to GitHub
```bash
# Remove the last commit but keep changes
git reset --soft HEAD~1

# Remove sensitive file from staging
git reset HEAD .env

# Recommit without the sensitive file
git commit -m "Your commit message"
```

### Option 2: If already pushed to GitHub
1. **Change the exposed secrets immediately**
2. Use tools like `git-filter-repo` or BFG Repo-Cleaner to remove from history
3. Force push (⚠️ Warning: This rewrites history)
4. Consider the repository compromised and rotate all credentials

## 📋 PRE-COMMIT CHECKLIST:

- [ ] `.env` file is NOT in git status
- [ ] No hardcoded passwords or API keys in code
- [ ] Database files are excluded via .gitignore
- [ ] `SECRET_KEY` is loaded from environment variables
- [ ] Debug mode is disabled for production
- [ ] All sensitive configuration uses environment variables

## 🛡️ PRODUCTION DEPLOYMENT CHECKLIST:

- [ ] Generated secure `SECRET_KEY` (32+ characters)
- [ ] Changed all default credentials
- [ ] Set `FLASK_ENV=production`
- [ ] Set `FLASK_DEBUG=False`
- [ ] Set `FLASK_HOST` appropriately (not 0.0.0.0 unless needed)
- [ ] Enabled HTTPS
- [ ] Configured proper CORS settings
- [ ] Using environment variables for all secrets
- [ ] Database credentials secured
- [ ] Regular security updates scheduled

## 🔍 SCAN FOR SECRETS:

Install and use git-secrets or similar tools:
```bash
# Using git-secrets
git secrets --install
git secrets --register-aws
git secrets --scan

# Using truffleHog
pip install truffleHog
truffleHog --regex --entropy=False .
```

## 📞 NEED HELP?

If you're unsure about security, please:
1. Review SECURITY.md
2. Open an issue (without posting actual secrets!)
3. Consult security best practices documentation

---

**Remember: Once a secret is in git history, consider it compromised!**
