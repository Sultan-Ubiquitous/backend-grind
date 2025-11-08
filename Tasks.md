## Tiny HTTP router

Task: Implement a minimal HTTP server that accepts GET /hello?name=... and responds Hello, <name>! (default Hello, world!).

Why: practice basic http modules and query parsing.

Constraints: no frameworks (use Node http / Python http.server or socketserver).

Hint: parse req.url (Node) or self.path (Python BaseHTTPRequestHandler).

## JSON stream filter

Task: Read a newline-delimited JSON file, output only objects where active === true (Node: streams, Python: iterating file).

Why: file I/O + streaming + JSON parsing.

Constraints: handle large file without loading whole file into memory.

Hint: in Node use readline or a streaming parser; in Python iterate lines and json.loads().

## Rate limiter (in-memory)

Task: Make a function allowRequest(userId) that permits N requests per minute per user; returns true/false.

Why: practice data structures & time windows.

Constraints: keep it in-memory (no DB). O(1) check typical.

Hint: sliding window using timestamps array or token-bucket with last refill time.

## Async race fixer

Task: Given three async tasks A,B,C (each resolves after random delay), run them concurrently but return the first successful result; if all fail, throw combined error.

Why: mastering Promise handling / asyncio.

Constraints: handle individual failures; don’t let one rejection cancel others.

Hint: Node: Promise.any (but polyfill behavior for older Node) or wrap with handlers; Python: asyncio.wait with FIRST_COMPLETED.

## Simple cache decorator/wrapper

Task: Implement a function decorator/wrapper that caches results of an async function keyed by args for X calls.

Why: understand higher-order functions and caching logic.

Constraints: support async functions and allow cache invalidation.

Hint: use a Map/dict of key→{value,timestamp} and JSON.stringify args for key (careful with unhashable objects in Python).

## SQL injection patch

Task: Given a buggy function that builds SQL by concatenation SELECT * FROM users WHERE name='${name}', fix it to safely query a SQLite/Postgres DB.

Why: security + parameterized queries.

Constraints: show the fixed query in both Node (pg/sqlite3) and Python (psycopg2/sqlite3).

Hint: use parameter placeholders ($1 or ?) and pass parameters separately.

## Health-check microservice

Task: Create a small /health endpoint that checks DB connectivity (mock), disk free space (or temp file write), and returns green/yellow/red JSON status.

Why: service health patterns and structured responses.

Constraints: simulate the DB check with a function that sometimes fails.

Hint: make checks concurrent and aggregate results; include timestamps.

## Unit-test a function

Task: Write unit tests for a function that computes groupBy(arr, keyFunc) — include edge cases.

Why: TDD / testing basics.

Constraints: use Jest (Node) and pytest (Python). Cover empty input, identical keys, exceptions.

Hint: test the exact shape of returned object/ dict.

## Mini message queue worker

Task: Implement a worker that reads jobs from a file-based queue (append JSON to a file), processes one job at a time, and marks jobs done (move to another file or rewrite).

Why: learn job processing, atomicity, idempotence.

Constraints: tolerate crashes — avoid re-processing done jobs.

Hint: use an atomic rename for “in-progress” file or write a processed flag.

## Debug/troubleshoot session

Task: Imitate a small broken snippet and fix it. Example bug: an async function returns before awaiting a DB call leading to undefined results. Reproduce the bug and fix it.

Why: practice reading stack traces, reasoning about async/sync boundaries.

Constraints: write both the broken and fixed versions, add comments explaining the fix.

Hint: common errors: missing await, not returning a Promise, forgetting callback->Promise conversion