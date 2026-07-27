FROM python:3.10-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

COPY src/requirements.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements.txt

RUN python3 -m playwright install --with-deps chromium

COPY src/ /app/src
WORKDIR /app

ENV HEADLESS=true
ENV BROWSER=chromium

CMD ["python3", "-m", "src.main"]
