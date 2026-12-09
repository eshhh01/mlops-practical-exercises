# Q18 - Scan the satellite image with Trivy

Install Docker and Trivy, then run these commands from the repository root:

```powershell
docker build -f questions/q14_satellite_docker/Dockerfile -t satellite-monitor:local .
trivy image --scanners vuln --severity HIGH,CRITICAL --exit-code 1 satellite-monitor:local
```

Or run the helper with a selected local image:

```powershell
.\questions\q18_satellite_trivy_scan\scan_image.ps1 satellite-monitor:local
```

Trivy exits non-zero when its configured severity filter finds vulnerabilities.
Review the report and update the base image or dependencies as appropriate;
do not treat a clean scan as proof of security.
