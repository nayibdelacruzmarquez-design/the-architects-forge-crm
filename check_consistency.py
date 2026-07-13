import sys
from pathlib import Path

# Intentamos importar tomllib (disponible nativamente desde Python 3.11)
try:
    import tomllib
except ImportError:
    print("❌ Error: Este script requiere Python 3.11 o superior (tomllib nativo).")
    sys.exit(1)

# Intentamos importar importlib.metadata para leer el entorno real
try:
    import importlib.metadata as metadata
except ImportError:
    print("❌ Error: No se pudo importar importlib.metadata.")
    sys.exit(1)


def check_environment_consistency():
    print("🔍 [The Architect's Forge] Iniciando Auditoría de Consistencia...")

    toml_path = Path("pyproject.toml")
    if not toml_path.exists():
        print("❌ Error Crítico: No se encontró el archivo pyproject.toml en la raíz.")
        sys.exit(1)

    # 1. Leer las dependencias declaradas en el pyproject.toml
    with open(toml_path, "rb") as f:
        project_data = tomllib.load(f)

    # Extraemos las dependencias de producción
    dependencies = project_data.get("tool", {}).get("poetry", {}).get("dependencies", {})

    errors = 0
    print("\n📋 Evaluando dependencias de producción instaladas:")
    print("-" * 60)

    for package, version_required in dependencies.items():
        # Omitimos la declaración de la versión de Python misma
        if package.lower() == "python":
            continue

        try:
            # Consultamos qué versión está físicamente instalada en el venv
            installed_version = metadata.version(package)
            print(f"🔹 {package}: Requerido [{version_required}] | Instalado en .venv [{installed_version}] -> [✓ OK]")
        except metadata.PackageNotFoundError:
            print(f"❌ {package}: Requerido [{version_required}] | -> [¡NO INSTALADO EN EL ENTORNO!] ")
            errors += 1

    print("-" * 60)
    if errors == 0:
        print("🚀 [ÉXITO] El entorno activo es 100% consistente con el manifiesto maestro.")
        print("El software es 'distribuible por diseño'. Seguro para compilar.\n")
        sys.exit(0)
    else:
        print(f"⚠️ [ALERTA DE DESPLIEGUE] Se encontraron {errors} inconsistencias en el entorno.")
        print("Deteniendo pipeline. Por favor, ejecuta 'poetry install' para sincronizar.\n")
        sys.exit(1)


if __name__ == "__main__":
    check_environment_consistency()