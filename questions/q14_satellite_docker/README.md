# Q14 - Satellite monitoring in Docker

Build from the repository root and run the container:

```powershell
docker build -f questions/q14_satellite_docker/Dockerfile -t satellite-monitor:local .
docker run --rm satellite-monitor:local
```

The application fills a missing battery temperature for reporting and counts
the anomaly labels. The included `requirements.txt` lists its runtime
dependency.
