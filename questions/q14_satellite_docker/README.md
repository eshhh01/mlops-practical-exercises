# Q14 - Satellite monitoring in Docker

Build from the repository root and run the container:

```powershell
docker build -f questions/q14_satellite_docker/Dockerfile -t satellite-monitor:local .
docker run --rm satellite-monitor:local
```

## Push the image to GitHub Container Registry

Authenticate with GitHub CLI first. Your GitHub token must have the
`write:packages` permission.

```powershell
gh auth token | docker login ghcr.io -u eshhh01 --password-stdin
docker build -f questions/q14_satellite_docker/Dockerfile -t ghcr.io/eshhh01/satellite-monitor:latest .
docker push ghcr.io/eshhh01/satellite-monitor:latest
```

The published image will be available at
`ghcr.io/eshhh01/satellite-monitor:latest`.

The application fills a missing battery temperature for reporting and counts
the anomaly labels. The included `requirements.txt` lists its runtime
dependency.
