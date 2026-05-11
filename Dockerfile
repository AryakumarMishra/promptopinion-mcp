FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY ./python/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY ./python ./

CMD ["python", "main.py"]