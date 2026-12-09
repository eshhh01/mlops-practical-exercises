# Q13 - Heat-wave application in Docker

From the repository root, build and run the image:

```powershell
docker build -f questions/q13_heatwave_docker/Dockerfile -t heatwave-practical .
docker run --rm heatwave-practical
```

The root directory is the build context so the Dockerfile can copy the shared
weather dataset into the same repository-relative layout used by the script.
The image installs only the pandas runtime dependency listed in this folder.
