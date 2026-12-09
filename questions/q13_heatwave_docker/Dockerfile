FROM python:3.12-slim

WORKDIR /app
COPY questions/q13_heatwave_docker/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY datasets /app/datasets
COPY questions/q13_heatwave_docker /app/questions/q13_heatwave_docker
WORKDIR /app/questions/q13_heatwave_docker
CMD ["python", "app.py"]
