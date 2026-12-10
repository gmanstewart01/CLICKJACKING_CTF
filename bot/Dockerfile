FROM mcr.microsoft.com/playwright/python:v1.47.0-jammy
WORKDIR /app
RUN pip install --no-cache-dir flask playwright==1.47.0
COPY bot.py .
CMD ["python", "bot.py"]
