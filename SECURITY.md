# Security Policy

## Supported Versions

Currently supported versions with security updates:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |
| < 1.0   | :x:                |

## Reporting a Vulnerability

We take security vulnerabilities seriously. If you discover a security issue, please follow these steps:

### 1. Do Not Disclose Publicly

Please do not create a public GitHub issue for security vulnerabilities.

### 2. Report Privately

Send details to: security@example.com

Include:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

### 3. Response Timeline

- **Initial Response**: Within 48 hours
- **Assessment**: Within 5 business days
- **Fix Timeline**: Depends on severity
  - Critical: 7 days
  - High: 14 days
  - Medium: 30 days
  - Low: 90 days

### 4. Disclosure Process

1. We'll acknowledge your report
2. We'll investigate and confirm the issue
3. We'll develop and test a fix
4. We'll release the fix
5. We'll publicly disclose the vulnerability after the fix is released

## Security Measures

### Current Security Features

- Input validation on all user inputs
- Dependency scanning with Safety
- Static code analysis with Bandit
- Container security (non-root user)
- Rate limiting support
- HTTPS support with nginx
- Environment-based configuration
- Secure logging (no sensitive data)

### Best Practices

When using ClassificationComparator:

1. **Keep Dependencies Updated**
   ```bash
   pip install --upgrade -r requirements-prod.txt
   ```

2. **Use Environment Variables**
   - Never commit secrets to git
   - Use `.env` for sensitive configuration

3. **Run Security Scans**
   ```bash
   make security-check
   ```

4. **Use HTTPS in Production**
   - Configure SSL/TLS certificates
   - Enable HTTPS in nginx configuration

5. **Limit File Upload Size**
   - Configure MAX_UPLOAD_SIZE_MB in .env

6. **Monitor Logs**
   - Review logs regularly for suspicious activity
   - Use structured logging for audit trails

7. **Use Latest Stable Version**
   - Update to the latest version regularly
   - Check release notes for security fixes

## Dependencies

We regularly scan dependencies for known vulnerabilities:

- Automated scans run weekly via GitHub Actions
- Manual reviews before major releases
- Security updates are prioritized

## Known Security Considerations

### Machine Learning Models

- Models trained on user data may memorize sensitive information
- Be cautious with proprietary datasets
- Consider privacy implications of data uploads

### File Uploads

- CSV and LIBSVM files are processed server-side
- Validate file contents before processing
- Limit file sizes to prevent DoS

### API Endpoints

- Streamlit health endpoint is exposed
- Consider authentication for production deployments
- Use rate limiting to prevent abuse

## Security Updates

Security updates are released as soon as possible after a vulnerability is confirmed. We recommend:

- Subscribe to repository releases
- Enable GitHub security alerts
- Regularly check for updates

## Contact

- Security issues: security@example.com
- General questions: support@example.com
- GitHub Issues: https://github.com/TahiryRa/ClassificationComparator/issues

## Acknowledgments

We appreciate responsible disclosure and will acknowledge security researchers who report vulnerabilities (unless they prefer to remain anonymous).
