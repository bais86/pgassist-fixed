FROM python:3.11-slim
RUN useradd -ms /bin/bash appuser
WORKDIR /app
COPY api/requirements.txt /app/api/requirements.txt
RUN pip install --no-cache-dir -r /app/api/requirements.txt && pip install --no-cache-dir celery==5.4.0
COPY api /app/api
COPY worker /app/worker
RUN chown -R appuser:appuser /app
USER appuser
ENV PYTHONUNBUFFERED=1
