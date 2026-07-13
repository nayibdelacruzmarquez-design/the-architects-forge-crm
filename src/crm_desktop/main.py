import os
import sys
from crm_desktop.core.security import load_environment
from crm_desktop.data.database import test_database_connection
from crm_desktop.gui.interface import render_welcome_screen


def pre_flight_check():
    """Validaciones de infraestructura obligatorias antes de arrancar la interfaz."""
    print(" [The Architect's Forge] Iniciando script de pre-vuelo...")

    # 1. Cargar Variables de Entorno Seguras (.env)
    load_environment()
    crm_env = os.getenv("CRM_ENV", "production")
    print(f" Entorno de ejecución cargado: [{crm_env.upper()}]")

    # 2. Verificar conectividad de Base de Datos local
    if test_database_connection():
        print(" Conexión a Base de Datos local: [ESTABLE]")
    else:
        print(" Conexión a Base de Datos local: [FALLIDA]")
        sys.exit(1)


def main():
    pre_flight_check()

    # Lanzar la pantalla si las validaciones pasaron
    render_welcome_screen()


if __name__ == "__main__":
    main()