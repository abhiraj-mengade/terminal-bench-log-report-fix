Parse the Apache-style access log at `/app/access.log` and write a JSON report to `/app/report.json`.

Success criteria:

1. `/app/report.json` exists and contains a JSON object with exactly the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is an integer equal to the number of non-empty log lines in `/app/access.log`.
3. `unique_ips` is an integer equal to the number of distinct client IP addresses, using the first whitespace-delimited field of each non-empty log line.
4. `top_path` is a string equal to the request path that appears most often in the quoted HTTP request, such as `/index.html`.
