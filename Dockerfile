FROM mcr.microsoft.com/playwright:latest

RUN apt-get update -qq && apt-get install -y -qq python3-pip && rm -rf /var/lib/apt/lists/*

COPY src/requirements.txt /tmp/
RUN python3 -m pip install --no-cache-dir -r /tmp/requirements.txt

RUN python3 -m playwright install chromium

COPY src/ /app/src
WORKDIR /app

ENV HEADLESS=true
ENV BROWSER=chromium

CMD ["python3", "-m", "src.main"]
