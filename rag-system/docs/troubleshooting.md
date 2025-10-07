# Troubleshooting Guide

## Service Won't Start

If the service fails to start:

1. **Check logs**: `docker logs app-name` or `docker-compose logs -f`
2. **Verify environment**: Check `.env` file has all required variables
3. **Check ports**: Ensure port 3000 is not already in use: `lsof -i :3000`
4. **Restart services**: `docker-compose restart`
5. **Rebuild if needed**: `docker-compose up --build`

### Common startup errors:

**"Port already in use"**
```bash
# Find process using port
lsof -i :3000
# Kill the process
kill -9 <PID>
```

**"Cannot find module"**
```bash
# Rebuild node_modules
docker-compose run --rm app npm install
```

## Database Connection Issues

Common database errors and solutions:

### "Connection refused"
- **Check**: Is DB container running? `docker ps | grep postgres`
- **Fix**: Start database: `docker-compose up -d postgres`
- **Verify**: `docker logs postgres`

### "Authentication failed"
- **Check**: Verify credentials in `.env` file
- **Fix**: Update DATABASE_URL with correct password
- **Verify**: Test connection: `psql $DATABASE_URL`

### "Connection timeout"
- **Check**: Network connectivity between containers
- **Fix**: Ensure containers are on same network
- **Debug**: `docker network inspect <network_name>`

### "Too many connections"
- **Check**: Current connections: `SELECT count(*) FROM pg_stat_activity;`
- **Fix**: Close idle connections or increase max_connections
- **Monitor**: `docker exec postgres pg_top`

## Memory Issues

If experiencing out of memory errors:

1. **Check usage**: `docker stats` to see memory consumption
2. **Increase limits**: Edit docker-compose.yml:
   ```yaml
   services:
     app:
       mem_limit: 2g
       mem_reservation: 1g
   ```
3. **Optimize queries**: Check slow queries in database
4. **Reduce batch sizes**: Process data in smaller chunks

### Memory leak detection

```bash
# Monitor memory over time
watch -n 5 'docker stats --no-stream'

# Check Node.js heap
docker exec app node --expose-gc --inspect app.js
```

## API Errors

### 500 Internal Server Error

1. **Check logs**: `docker logs app-name | grep ERROR`
2. **Verify dependencies**: All services running
3. **Check database**: Connection pool not exhausted
4. **Review code**: Recent changes causing issues

### 404 Not Found

- **Check routes**: Verify route is registered
- **Check path**: Ensure correct URL path
- **Check method**: GET vs POST mismatch

### 401 Unauthorized

- **Check token**: Valid JWT token in Authorization header
- **Check expiry**: Token not expired
- **Check permissions**: User has required permissions

## Performance Issues

### Slow API responses

1. **Check database**: Slow queries
   ```sql
   SELECT * FROM pg_stat_statements
   ORDER BY mean_exec_time DESC LIMIT 10;
   ```
2. **Check cache**: Redis hit rate
3. **Check network**: Latency between services
4. **Add indexes**: Missing database indexes

### High CPU usage

1. **Profile code**: Use profiling tools
2. **Check loops**: Infinite loops or inefficient algorithms
3. **Monitor**: `docker stats` for real-time usage
4. **Scale**: Add more instances if needed

## Cache Issues

### Redis connection errors

```bash
# Test Redis connection
docker exec redis redis-cli ping

# Check Redis logs
docker logs redis

# Flush cache if corrupted
docker exec redis redis-cli FLUSHALL
```

## Deployment Failures

### Build fails

1. **Check Dockerfile**: Syntax errors
2. **Check dependencies**: All packages available
3. **Clean build**: `docker-compose build --no-cache`

### Deploy script fails

1. **Check permissions**: Ensure execute permissions: `chmod +x scripts/deploy.sh`
2. **Check credentials**: AWS/Cloud credentials valid
3. **Check network**: Firewall or VPN issues

## Getting Help

If you can't solve the issue:

1. **Check documentation**: Review relevant docs
2. **Search logs**: Full error messages in logs
3. **Ask team**: Post in #help Slack channel
4. **Create ticket**: For persistent issues

### Useful debugging commands

```bash
# Container shell access
docker exec -it app-name /bin/bash

# View all logs
docker-compose logs -f

# Check container health
docker inspect app-name

# Network debugging
docker network ls
docker network inspect bridge
```
