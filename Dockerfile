FROM mcr.microsoft.com/playwright:latest

WORKDIR /app

COPY saucedemo_tests/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY saucedemo_tests/ .

ENV HEADLESS=true
ENV BROWSER=chromium

CMD ["python3", "main.py"]
