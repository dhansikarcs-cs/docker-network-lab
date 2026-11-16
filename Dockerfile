FROM python:3.12-slim

WORKDIR /lab
COPY api.py client.py ./

CMD ["python", "api.py"]
