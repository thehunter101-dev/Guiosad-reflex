FROM python:3.12.14-slim AS builder

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    unzip \
    curl \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN reflex init
RUN reflex export --frontend-only --no-zip

FROM python:3.12.14-slim

WORKDIR /app
RUN adduser --disabled-password --home /app reflex

COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin
COPY --chown=reflex:reflex --from=builder /app /app

USER reflex
ENV PYTHONUNBUFFERED=1
STOPSIGNAL SIGKILL

EXPOSE 8000

CMD ["sh", "-c", "[ -d alembic ] && reflex db migrate; exec reflex run --env prod --backend-only"]
