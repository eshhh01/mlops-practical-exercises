FROM python:3.12-slim

WORKDIR /app
COPY questions/q14_satellite_docker/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY datasets /app/datasets
COPY questions/q14_satellite_docker /app/questions/q14_satellite_docker
WORKDIR /app/questions/q14_satellite_docker
CMD ["python", "sat_app.py"]
