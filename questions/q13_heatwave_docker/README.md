# Q13 - Heat-wave application in Docker

From the repository root, build and run the image:

```powershell
docker build -f questions/q13_heatwave_docker/Dockerfile -t heatwave-practical .
docker run --rm heatwave-practical
```

## Push the image to GitHub Container Registry

Authenticate with GitHub CLI first. Your GitHub token must have the
`write:packages` permission.

```powershell
gh auth token | docker login ghcr.io -u eshhh01 --password-stdin
docker build -f questions/q13_heatwave_docker/Dockerfile -t ghcr.io/eshhh01/heatwave-practical:latest .
docker push ghcr.io/eshhh01/heatwave-practical:latest
```

The published image will be available at
`ghcr.io/eshhh01/heatwave-practical:latest`.

The root directory is the build context so the Dockerfile can copy the shared
weather dataset into the same repository-relative layout used by the script.
The image installs only the pandas runtime dependency listed in this folder.
