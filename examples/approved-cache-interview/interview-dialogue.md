# Cache stampede interview — draft dialogue

**Interviewer:** A popular product page gets thousands of visitors. Its cache
expires, and suddenly every request hits the database. How would you stop the
database from crashing?

**Candidate:** That is a cache stampede. First, I would ask whether users can
accept a slightly old result. A product listing might allow it; an account
balance might not.

**Interviewer:** Suppose the product listing can be stale for a limited time.
What would you do?

**Candidate:** I would keep the old value beyond its fresh period. When a
request finds it stale, the service can return it immediately and try to start a
refresh. A per-key lock lets one worker query the database. Other workers
continue serving the old value. Once the refresh succeeds, the worker stores the
new value, and later requests receive fresh data.

**Interviewer:** What if the worker holding the lock crashes?

**Candidate:** The lock needs an expiry. It also needs a unique ownership token,
so an old worker cannot release another worker's lock. But a lease can expire
while a refresh is still running. I would use version checks or fencing,
enforced by the destination, to stop an old worker from overwriting a newer
result.

**Interviewer:** What if there is no cached value, or it is too old to serve?

**Candidate:** I would combine requests for the same key, wait for a short,
bounded time, then return a controlled error or fallback. I would cap concurrent
database refreshes and use timeouts and backoff. That protects the database if
the cache or lock service fails.

**Interviewer:** Would adding random expiry times solve the problem?

**Candidate:** Jitter spreads refreshes across different keys, but it does not
solve a stampede on one hot key by itself. I would monitor cache misses, stale
responses, refresh latency, lock contention, and database load. The right
freshness limit and failure behavior depend on the product's requirements.
