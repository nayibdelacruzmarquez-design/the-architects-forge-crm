import sys
from pathlib import Path


def get_bundle_dir() -> Path:
    """
    Obtiene la ruta raíz del proyecto de forma dinámica.
    Soporta la ejecución en entorno de desarrollo (PyCharm/Terminal)
    y entornos empaquetados congelados (PyInstaller/Nuitka).
    """
    # Si la app está empaquetada (congelada) por PyInstaller,
    # usa el directorio temporal sys._MEIPASS
    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
        return Path(sys._MEIPASS)

    # Si está en desarrollo, regresa al directorio raíz del paquete (crm_desktop)
    return Path(__file__).resolve().parent.parent


def get_asset_path(relative_path: str) -> Path:
    """
    Devuelve la ruta absoluta hacia un recurso visual (UI Asset)
    garantizando portabilidad entre Sistemas Operativos.
    """
    asset_path = get_bundle_dir() / "gui" / "assets" / relative_path

    # Validación preventiva de pre-vuelo
    if not asset_path.exists():
        print(f"⚠️ Alerta de Infraestructura: Asset no encontrado en {asset_path}")

    return asset_path


def get_db_path() -> Path:
    """
    Retorna la ruta absoluta para la base de datos local SQLite.
    """
    db_dir = get_bundle_dir() / "data"
    # Asegura que la carpeta exista en la máquina destino
    db_dir.mkdir(parents=True, exist_ok=True)
    return db_dir / "local.db"