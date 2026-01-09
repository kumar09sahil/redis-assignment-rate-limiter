# Redis Fixed Window Rate Limiter (POC)

## Objective
Implement a Redis-backed fixed window rate limiter that limits requests per IP and API route.

## Redis Key Design
Key format:
rate_limit:{ip_address}:{api_route}

Example:
rate_limit:1.1.1.1:/order

Value:
Integer request count

## Expiration Handling
- First request sets TTL using EXPIRE
- Redis automatically deletes key after window expiry
- New request starts a fresh window

## Algorithm
1. INCR key
2. If count == 1 → set EXPIRE
3. If count <= max_requests → allow
4. Else → block

## Assumptions
- Single Redis instance
- Fixed window (not sliding)
- No HTTP server (POC)

## How to Run
```bash
python test_driver.py
