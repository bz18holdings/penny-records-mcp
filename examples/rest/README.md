# REST examples

Every tool is also a plain HTTPS endpoint. Send your key as `Authorization: Bearer <key>` from server-side code only. The full list, with inputs, prices and example arguments, is in the [OpenAPI file](https://api.pennyrecords.com/openapi.json).

- `GET` with query parameters for most tools; any tool also accepts `POST` with a JSON body of its inputs (use that for anything private, since URLs end up in logs).
- Answers are JSON and include `sources` (links to where the data came from) and often `next_steps`.
- Errors carry `"charged": false`. 401 = missing or bad key, 402 = out of free calls and credit, 502 = the government source failed (retry later; still free).

Files: [curl.sh](curl.sh) · [python_requests.py](python_requests.py) · [node_fetch.mjs](node_fetch.mjs)
