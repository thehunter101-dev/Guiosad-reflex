"""Punto de entrada de un solo servicio en producción.

Ejecuta el backend Reflex con el frontend precompilado montado en la misma raíz,
sirviendo todo (API, WebSockets y activos estáticos) en un solo puerto HTTP.
"""

import os

# Asegurar modo producción antes de cargar módulos de Reflex
os.environ.setdefault("REFLEX_ENV_MODE", "prod")

# El frontend ya fue compilado y exportado durante el build Docker.
# Evita que Reflex intente recompilar e invocar bun/npm al arrancar en runtime.
# En reflex_base.environment las variables internas llevan doble guión bajo (__REFLEX_SKIP_COMPILE).
from reflex_base.environment import environment  # noqa: E402

environment.REFLEX_SKIP_COMPILE.set(True)

from reflex.config import get_config  # noqa: E402
from reflex.utils.exec import run_backend_prod  # noqa: E402


def main() -> None:
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    run_backend_prod(
        host,
        port,
        get_config().loglevel.subprocess_level(),
        mount_frontend_compiled_app=True,
    )


if __name__ == "__main__":
    main()
