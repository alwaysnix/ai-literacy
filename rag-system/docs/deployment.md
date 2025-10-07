# Deployment Guide

## Production Deployment

To deploy to production:

1. **Run tests**: `npm test` - Ensure all tests pass
2. **Build production**: `npm run build` - Create optimized build
3. **Deploy**: `./scripts/deploy.sh production` - Deploy to production
4. **Monitor**: https://status.example.com - Watch for errors
5. **Verify**: Check health endpoints at `/health`

### Pre-deployment Checklist

- [ ] All tests passing
- [ ] Code reviewed and approved
- [ ] Database migrations ready
- [ ] Environment variables configured
- [ ] Monitoring alerts active

## Staging Deployment

For staging environment:

1. **Push to staging**: `git push origin staging`
2. **Auto-deploy**: GitHub Actions handles deployment automatically
3. **Verify**: https://staging.example.com
4. **Run smoke tests**: `npm run test:staging`

### Staging URL
https://staging.example.com

## Development Deployment

For local development:

1. **Install dependencies**: `npm install`
2. **Set environment**: Copy `.env.example` to `.env`
3. **Start database**: `docker-compose up -d postgres redis`
4. **Run migrations**: `npm run migrate`
5. **Start dev server**: `npm run dev`

Access at: http://localhost:3000

## Rollback Procedure

If you need to rollback a deployment:

1. **Find previous version**: `git log --oneline`
2. **Execute rollback**: `./scripts/rollback.sh <version>`
3. **Verify rollback**: Check health endpoints
4. **Notify team**: Post in #deployments Slack channel

## Health Checks

Check system health:

- **API Health**: `curl https://api.example.com/health`
- **Database**: `curl https://api.example.com/health/db`
- **Cache**: `curl https://api.example.com/health/cache`

## Environment Variables

Required environment variables for deployment:

```bash
DATABASE_URL=postgresql://user:pass@host:5432/db
REDIS_URL=redis://host:6379
API_KEY=your-api-key-here
NODE_ENV=production
LOG_LEVEL=info
```
