import sqlite3
from crm_desktop.utils.paths import get_db_path

def test_database_connection() -> bool:
    """
    Intenta abrir una conexión con la base de datos SQLite local
    para asegurar que el almacenamiento es 'distribuible por diseño'.
    """
    db_path = get_db_path()
    try:
        # Conecta (o crea si no existe) la base de datos local
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        # Crear una tabla de prueba simple si no existe
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS system_check (
                id INTEGER PRIMARY KEY,
                status TEXT
            )
        """)
        conn.commit()
        conn.close()
        return True
    except sqlite3.Error as e:
        print(f"❌ Error crítico de Base de Datos: {e}")
        return False