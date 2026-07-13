import os
from crm_desktop.core.security import load_environment
from crm_desktop.data.database import test_database_connection
from crm_desktop.utils.paths import get_asset_path

def test_environment_loading():
    """Valida que el sistema de carga de entornos no rompa el flujo."""
    load_environment()
    # No debe tronar y debe asegurar que exista una configuración
    assert os.getenv("CRM_ENV") is not None

def test_sqlite_connectivity():
    """Prueba unitaria de conectividad de la base de datos local."""
    # Debe ser capaz de inicializar la base de datos SQLite portátil
    connection_success = test_database_connection()
    assert connection_success is True

def test_assets_presence():
    """Verifica que los archivos críticos de la interfaz existan."""
    logo = get_asset_path("logo.svg")
    icon = get_asset_path("icon.png")
    assert logo.exists() is True
    assert icon.exists() is True
