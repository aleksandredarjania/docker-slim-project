# Docker image optimization and non-root runtime

Student: Aleksandre Darjania , Group: 11 o'clock

## Application
Flask + gunicorn, Python 3.13, port 8000.
Endpoints: GET /, GET /health, POST /visits

## Build and run
```bash
docker build -f Dockerfile.baseline -t app:baseline .
docker build -t app:optimized .
docker run -d --name app-opt -p 127.0.0.1:8002:8000 app:optimized
curl http://127.0.0.1:8002/health
```

## Architecture
```mermaid
flowchart LR
  C[Build context] --> B[Baseline: full image, root]
  C --> S1[build stage: venv + dependencies]
  S1 -- COPY --from=build --> S2[runtime stage: slim, UID 10001]
```

## Base images
- Baseline: python:3.13.13-trixie (full, for local comparison only)
- Optimized: python:3.13.13-slim-trixie (small, same Python and Debian version)

## Non-root
User app (UID 10001). Only /app/data is owned by this user.

## Results
| Metric | Baseline | Optimized |
| --- | --- | --- |
| Size | 1.64 GB | 186 MB (88.7% smaller) |
| Build time | 25.6 s | 14.8 s |
| UID | 0 | 10001 |

Build context: 6.9 MB before .dockerignore, 16 KB after.

## Cleanup
```bash
docker rm -f app-base app-opt
docker image rm app:baseline app:optimized app:ctx
```
