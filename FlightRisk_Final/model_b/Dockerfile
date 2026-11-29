FROM python:3.11-slim
WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY test_app.py .
COPY dashboard.py .
COPY FlightRisk_Dashboard.html .
COPY artifacts artifacts

EXPOSE 8000

CMD ["uvicorn","dashboard:app","--host","0.0.0.0","--port","8000"]
