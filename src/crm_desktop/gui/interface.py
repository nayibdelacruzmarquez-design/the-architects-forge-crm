import sys
from crm_desktop.utils.paths import get_asset_path


def render_welcome_screen():
    """
    Simula el renderizado de la interfaz gráfica de usuario (GUI)
    del CRM utilizando los assets validados por el pipeline.
    """
    logo_path = get_asset_path("logo.svg")
    icon_path = get_asset_path("icon.png")

    print("\n--------------------------------------------------")
    print("      INICIANDO INTERFAZ GRÁFICA DEL CRM         ")
    print("--------------------------------------------------")
    print(f"🎨 Cargando Ventana Principal...")
    print(f"🔖 Icono de aplicación enlazado: {icon_path.name}")
    print(f"🖼️ Logotipo vectorial renderizado desde: {logo_path.name}")
    print("--------------------------------------------------")
    print(" [✓] UI cargada de forma portátil y segura.")
    print("--------------------------------------------------\n")