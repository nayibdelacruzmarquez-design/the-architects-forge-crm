import os
from pathlib import Path
from crm_desktop.utils.paths import get_bundle_dir


def load_environment():
    """
    Busca y carga manualmente el archivo .env desde la raíz del proyecto.
    Evita depender de librerías externas pesadas en producción.
    """
    # El archivo .env está en la raíz, un nivel arriba de 'src'
    env_path = get_bundle_dir().parent / ".env"

    if env_path.exists():
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                # Limpiar línea y omitir comentarios o líneas vacías
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                # Separar por el primer signo '='
                if "=" in line:
                    key, value = line.split("=", 1)
                    os.environ[key.strip()] = value.strip()
    else:
        # Si no existe el .env real, usamos el entorno por defecto
        os.environ.setdefault("CRM_ENV", "production")


def get_secret_key() -> str:
    """Devuelve la clave de cifrado simétrico cargada del entorno."""
    load_environment()
    return os.getenv("SECRET_ENCRYPTION_KEY", "FALLBACK_INSECURE_KEY_32_BYTES_")