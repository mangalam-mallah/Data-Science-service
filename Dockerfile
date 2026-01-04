FROM python:3.11-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY dist/ds-service-1.0.tar.gz .

RUN pip install --upgrade pip \
 && pip install --no-cache-dir ds-service-1.0.tar.gz

EXPOSE 8010

CMD ["python", "-m", "app"]
