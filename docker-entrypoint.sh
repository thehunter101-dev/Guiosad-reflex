#!/bin/sh
set -eu

echo "==> Iniciando GUIOSAD en modo producción (un solo servicio)..."

: "${DATABASE_URL:?ERROR: La variable de entorno DATABASE_URL no está configurada}"

echo "==> Aplicando migraciones de base de datos (Alembic)..."
max_intentos=10
intento=1

until alembic upgrade head; do
  if [ "$intento" -ge "$max_intentos" ]; then
    echo "ERROR: Fallaron las migraciones tras $max_intentos intentos."
    exit 1
  fi
  echo "Base de datos no disponible o ocupada. Reintentando en 3s ($intento/$max_intentos)..."
  intento=$((intento + 1))
  sleep 3
done

echo "==> Migraciones completadas exitosamente."

echo "==> Verificando/ejecutando seed inicial del catálogo..."
python -m guiospro.models.seed || {
  echo "ADVERTENCIA: El seed reportó un error o ya existía."
}

echo "==> Arrancando servidor HTTP/WebSocket en el puerto ${PORT:-8000}..."
exec python serve.py
