# Security Policy

## Supported Versions

We release patches for security vulnerabilities. Currently supported versions:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability, please do NOT open a public issue.

Instead, please send an email to the repository owner or open a private security advisory through GitHub.

Please include:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if available)

We will respond as quickly as possible and work with you to address the issue.

## Security Best Practices

### Critical Security Measures

#### 1. SECRET_KEY Management
**CRITICAL**: The Flask SECRET_KEY must be:
- Generated using cryptographically secure random generator
- Minimum 32 characters long
- Stored in environment variables, NEVER in code
- Different for each environment (dev/staging/prod)
- Rotated regularly (at least quarterly)

```python
# Generate a secure key:
python -c "import secrets; print(secrets.token_hex(32))"
```

#### 2. Credential Management
- **NEVER** commit `.env` files to version control
- **NEVER** hardcode passwords, API keys, or tokens in code
- Use environment variables for all sensitive data
- Change default credentials immediately
- Implement proper password hashing (bcrypt, argon2)

#### 3. Database Security
- Store database credentials in environment variables
- Use parameterized queries to prevent SQL injection
- Implement proper access controls
- Enable database encryption at rest
- Regular backups with encryption

#### 4. Authentication & Authorization
- Replace the demo authentication with proper user system
- Implement password hashing (Flask-Bcrypt)
- Add rate limiting for login attempts
- Implement session timeout
- Use HTTPS only cookies in production
- Add CSRF protection
- Implement 2FA for sensitive operations

#### 5. Input Validation
- Validate and sanitize all user inputs
- Use Flask-WTF for form validation
- Implement content security policy
- Escape output to prevent XSS attacks
- Limit file upload sizes and types

#### 6. Network Security
- Use HTTPS in production (TLS 1.2+)
- Configure CORS properly (not `*` in production)
- Bind to localhost (127.0.0.1) in development
- Use a reverse proxy (nginx) in production
- Implement rate limiting

#### 7. Application Configuration
- Set `FLASK_ENV=production` in production
- Disable debug mode in production (`DEBUG=False`)
- Don't expose stack traces to users
- Implement proper error handling
- Use security headers (HSTS, X-Frame-Options, etc.)

#### 8. Dependencies
- Keep all dependencies up to date
- Use `pip install --upgrade`
- Regularly check for vulnerabilities with `pip-audit`
- Pin dependency versions in `requirements.txt`
- Use virtual environments

### Quick Security Audit Commands

```bash
# Check for exposed secrets
python security_check.py

# Verify .gitignore is working
git status

# Check for security vulnerabilities in dependencies
pip install pip-audit
pip-audit

# Scan for security issues
pip install bandit
bandit -r . -f json

# Check Python code quality
pip install pylint
pylint app.py
```

## Known Security Considerations

⚠️ **Current Implementation Warnings**:

1. **Demo Authentication**: The application includes a demo authentication system
   - **Previous version**: Used hardcoded "admin/admin" credentials (REMOVED)
   - **Current version**: Loads credentials from environment variables
   - **Action Required**: Implement proper database-backed authentication
   - **Status**: Development only - DO NOT use in production

2. **Secret Key**: Application now uses environment variables
   - **Action Required**: Generate and set a secure SECRET_KEY in .env
   - **Status**: Critical for production

3. **Debug Mode**: Controlled via environment variables
   - **Action Required**: Ensure `FLASK_DEBUG=False` in production
   - **Status**: Critical for production

4. **CORS Configuration**: Currently allows all origins
   - **Action Required**: Configure specific allowed origins
   - **Status**: Required for production

5. **No CSRF Protection**: Forms are not protected against CSRF
   - **Action Required**: Implement Flask-WTF with CSRF protection
   - **Status**: High priority

6. **No Rate Limiting**: Login attempts are not rate-limited
   - **Action Required**: Implement Flask-Limiter
   - **Status**: High priority

7. **Session Security**: Session configuration needs enhancement
   - **Action Required**: Configure secure session cookies
   - **Status**: Required for production

## Security Checklist for Production

### Before Deployment:
- [ ] Generated secure SECRET_KEY (32+ characters)
- [ ] Changed all default credentials
- [ ] Set `FLASK_ENV=production`
- [ ] Set `FLASK_DEBUG=False`
- [ ] Implemented proper user authentication with password hashing
- [ ] Added CSRF protection to all forms
- [ ] Configured CORS for specific origins only
- [ ] Enabled HTTPS with valid SSL certificate
- [ ] Set secure cookie flags (HttpOnly, Secure, SameSite)
- [ ] Implemented rate limiting for sensitive endpoints
- [ ] Added input validation for all user inputs
- [ ] Configured security headers
- [ ] Set up proper error handling (no stack traces to users)
- [ ] Implemented logging and monitoring
- [ ] Configured database with encryption
- [ ] Set up regular backups
- [ ] Reviewed and updated all dependencies
- [ ] Ran security audit tools (bandit, pip-audit)
- [ ] Implemented session timeout
- [ ] Added IP-based access controls if needed
- [ ] Set up WAF (Web Application Firewall)
- [ ] Configured DDoS protection

### Recommended Security Enhancements:

```python
# Add these to your Flask configuration for production:

# Session security
app.config['SESSION_COOKIE_SECURE'] = True  # HTTPS only
app.config['SESSION_COOKIE_HTTPONLY'] = True  # No JavaScript access
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'  # CSRF protection
app.config['PERMANENT_SESSION_LIFETIME'] = 1800  # 30 minutes

# Security headers
from flask_talisman import Talisman
Talisman(app, force_https=True)

# Rate limiting
from flask_limiter import Limiter
limiter = Limiter(app, key_func=get_remote_address)

# CSRF protection
from flask_wtf.csrf import CSRFProtect
csrf = CSRFProtect(app)
```

## Resources

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Flask Security Best Practices](https://flask.palletsprojects.com/en/latest/security/)
- [Python Security Best Practices](https://python.readthedocs.io/en/latest/library/security_warnings.html)

Thank you for helping keep SmartSearch and its users safe!
