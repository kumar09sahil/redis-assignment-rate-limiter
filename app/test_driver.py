import time
from rate_limiter import RateLimiter

rate_limiter = RateLimiter()

IP = "1.1.1.1"
ROUTE = "/order"
MAX_REQUESTS = 3
WINDOW = 10

test_times = [0, 3, 8, 9, 11]
start = time.time()

print("Time | Result")
print("---------------")

for t in test_times:
    time.sleep(max(0, start + t - time.time()))

    allowed = rate_limiter.allow_request(
        IP, ROUTE, MAX_REQUESTS, WINDOW
    )

    print(f"{t}s  | {'Allowed' if allowed else 'Blocked'}")
