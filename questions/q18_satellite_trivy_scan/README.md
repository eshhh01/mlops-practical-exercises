# Q18 - Scan the satellite image with Trivy

Install Docker and Trivy, then run these commands from the repository root:

```powershell
docker build -f questions/q14_satellite_docker/Dockerfile -t ghcr.io/eshhh01/satellite-monitor:latest .
trivy image --scanners vuln --severity HIGH,CRITICAL --exit-code 1 ghcr.io/eshhh01/satellite-monitor:latest
```

Or run the helper with a selected local image:

```powershell
.\questions\q18_satellite_trivy_scan\scan_image.ps1 ghcr.io/eshhh01/satellite-monitor:latest
```

Trivy exits non-zero when its configured severity filter finds vulnerabilities.
Review the report and update the base image or dependencies as appropriate;
do not treat a clean scan as proof of security.

To publish the scanned image to GitHub Container Registry, authenticate with
GitHub CLI (the token needs `write:packages`) and push the same tag:

```powershell
gh auth token | docker login ghcr.io -u eshhh01 --password-stdin
docker push ghcr.io/eshhh01/satellite-monitor:latest
```
