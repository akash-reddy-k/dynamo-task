There is an access log in the working directory. Analyze the traffic and write `/app/report.json` as JSON.

1. Create `/app/report.json`.
2. Make it a valid JSON object with `total_requests`, `unique_ips`, and `top_path` fields.
3. Set those fields to the access log summary: total request count, distinct client IP count, and the most frequently requested path.
