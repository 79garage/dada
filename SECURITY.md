# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in Dada, please report it privately using [GitHub's private vulnerability reporting](https://github.com/79garage/dada/security/advisories/new). This link opens the private report form where you can provide details about the vulnerability.

**Please do not** open a public issue for security vulnerabilities.

We will respond to your report as soon as possible and work with you to understand and address the issue.

## Supported Versions

Security updates are provided for the latest released version of Dada.

## Security Considerations

Dada is a set of skills for AI coding assistants. Please note:

- Skills run with the same privileges as your AI assistant
- For the standalone skill, verify the ZIP before use. The optional helper checks known Windows package hashes. Use only trusted folders and local services. Hashes do not identify the process listening on a port.
- Only enable automatic instructions in a workspace you control. Indexing can include untracked files. Check the permitted root and filters before connecting.
- Local file selection uses Git and Python to read project files
- The optional `dada-local` feature connects to local model servers (localhost only by default)
- The optional `dada-computer-use` feature controls a browser instance for web automation
- Never commit credentials, tokens, or sensitive data to your repository

See the [standalone setup guide](standalone/README.md) and the separate [plugin guide](PLUGIN.md).
