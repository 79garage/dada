# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in Dada, please report it privately through GitHub's security advisory feature:

1. Go to the [Security tab](https://github.com/79garage/dada/security/advisories/new) of this repository
2. Click "Report a vulnerability"
3. Provide details about the vulnerability

**Please do not** open a public issue for security vulnerabilities.

We will respond to your report as soon as possible and work with you to understand and address the issue.

## Supported Versions

Security updates are provided for the latest released version of Dada.

## Security Considerations

Dada is a set of skills for AI coding assistants. Please note:

- Skills run with the same privileges as your AI assistant
- Local file selection uses Git and Python to read project files
- The optional `dada-local` feature connects to local model servers (localhost only by default)
- The optional `dada-computer-use` feature controls a browser instance for web automation
- Never commit credentials, tokens, or sensitive data to your repository

For detailed information about security features, see the main README.
