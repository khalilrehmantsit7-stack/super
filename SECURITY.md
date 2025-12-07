# Security Checklist

## Deployment
- [ ] **Secrets Management**: Do NOT commit `.env` files. Use a secrets manager (e.g., AWS Secrets Manager, GitHub Secrets) for production.
- [ ] **HTTPS**: Ensure SSL/TLS is enabled for all public endpoints.
- [ ] **Database**: Change default passwords. Ensure DB is not exposed publicly (only accessible within Docker network or VPC).
- [ ] **Container Security**: Run containers as non-root users (configured in Dockerfile).

## Application
- [ ] **Input Validation**: Validate all inputs (Pydantic models handle this partially, but ensure strict types).
- [ ] **Rate Limiting**: Implement rate limiting on API endpoints to prevent abuse.
- [ ] **Authentication**: This MVP is anonymous. For production, implement OAuth2 or JWT auth.

## Operations
- [ ] **Backups**: Schedule regular database backups.
- [ ] **Updates**: Keep dependencies updated (`pip list --outdated`, `npm audit`).
- [ ] **Agent Autonomy**: Disable or restrict autonomous agents in production environments.
- [ ] **Code Review**: Mandatory code review before deploying to production.
