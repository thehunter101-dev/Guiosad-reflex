# =============================================================================
# Etapa 1: Builder (Instalación de dependencias y exportación del frontend)
# =============================================================================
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

# URL pública de la aplicación en Northflank (ej: https://mi-app.northflank.app)
# Reflex requiere esta URL en tiempo de compilación para los endpoints del cliente
ARG APP_URL=http://localhost:8000
ENV APP_URL=${APP_URL}

RUN reflex init --no-agents
RUN reflex export --frontend-only --no-zip

# Limpieza de dependencias de frontend y código fuente innecesario de node en .web
RUN rm -rf .web/node_modules \
           .web/.react-router \
           .web/app \
           .web/app_components \
           .web/components \
           .web/styles \
           .web/utils \
           .web/public

# =============================================================================
# Etapa 2: Runtime (Un solo servicio: Backend + Frontend montado)
# =============================================================================
FROM python:3.12.14-slim

WORKDIR /app

# git es requerido por GitPython/repo_ingestor para clonado de repositorios
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN adduser --disabled-password --home /app reflex

# Copiar paquetes instalados desde el builder
COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copiar aplicación compilada y scripts
COPY --chown=reflex:reflex --from=builder /app /app

RUN chmod +x /app/docker-entrypoint.sh

USER reflex

ENV PYTHONUNBUFFERED=1 \
    REFLEX_ENV_MODE=prod \
    __REFLEX_SKIP_COMPILE=true \
    REFLEX_TELEMETRY_ENABLED=false \
    GRANIAN_WORKERS=1 \
    HOST=0.0.0.0 \
    PORT=8000

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
  CMD python -c 'import os,urllib.request; urllib.request.urlopen("http://127.0.0.1:" + os.environ.get("PORT", "8000") + "/ping", timeout=3)'

ENTRYPOINT ["/app/docker-entrypoint.sh"]
