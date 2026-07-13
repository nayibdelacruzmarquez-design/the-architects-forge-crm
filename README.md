# The Architect's Manual: Python Deployment Pipeline
**Proyecto:** CRM Desktop - "Distribuible por Diseño"  
**Rol:** Lead Deployment Engineer  
**Ecosistema:** Python 3.11+ / Poetry

---
## Guía de Inicio Rápido
Para ejecutar la aplicación por primera vez:
1. Clonar el repositorio.
2. Ejecutar `make setup`.
3. Correr `poetry run python src/crm_desktop/main.py`.
## 1. Justificación de la "Armería" Técnica (Toolchain)

Para este proyecto de distribución masiva de software de escritorio, se ha vetado explícitamente el uso de `requirements.txt` manual debido a su incapacidad para garantizar la integridad del entorno a largo plazo. En su lugar, se seleccionó **Poetry** como gestor principal por las siguientes razones:

* **Determinismo Estricto (Lockfile):** A diferencia de `pip install`, Poetry genera un archivo `poetry.lock` que registra los hashes criptográficos y las versiones exactas de cada sub-dependencia. Esto elimina por completo el error de "ModuleNotFoundError" en las máquinas de los clientes.
* **Separación de Entornos Dinámica:** Permite aislar limpiamente las herramientas que solo usa el desarrollador (como `ruff` y `pytest`) para que no sean empaquetadas en el instalador final, manteniendo el entorno de producción por debajo de los **100MB** (Logro: *Ghost in the Machine*).
* **Gobierno de Código Centralizado:** En un único archivo (`pyproject.toml`) se administra la configuración de dependencias, el empaquetado y las reglas del Linter/Formateador (`Ruff`).

---

## 2. Diagrama de la Jerarquía de Dependencias

El entorno está estructurado bajo un diseño jerárquico que blinda el núcleo de la aplicación de agentes externos:

```text
[ pyproject.toml (Manifiesto Maestro) ]
       │
       ├──► Dependencias de Producción (Core App)
       │     ├──► cryptography (41.0.3) -> [Cifrado Local]
       │     └──► pydantic (^2.5)       -> [Validación de Modelos]
       │
       └──► Dependencias de Desarrollo (Entorno Aislado)
             ├──► ruff (Calidad de Código / Formateador)
             └──► pytest (Pruebas Unitarias de Infraestructura)
```
## 3. Guía de Despliegue en Máquinas Limpias (Bare Metal)
Para reconstruir este entorno idénticamente desde cero en cualquier sistema operativo, siga este protocolo de tres pasos:
### Paso 1: Clonar e instalar el gestor
```Bash
pip install poetry
```

### Paso 2: Aprovisamiento con un solo comando
El proyecto cuenta con un automatizador de tareas (Makefile). Ejecute el comando de pre-vuelo en la raíz:
```Bash
make setup
```
Este comando instalará las dependencias de forma local dentro de la carpeta .venv/ del proyecto y enlazará los manifiestos.
### Paso 3: Auditoria de consistencia y pruebas
```Bash
make test
poetry run python check_consistency.py
```
## 4. Guía de Solución de Problemas (Troubleshooting)
### 🚨 Conflicto 1: "pyproject.toml changed significantly since poetry.lock..."
* Causa: Se modificó manualmente el archivo pyproject.toml agregando o cambiando una librería, rompiendo la sincronización con el candado de seguridad.

* Solución: Ejecute poetry lock en la terminal para recalcular los hashes criptográficos y actualizar el manifiesto de seguridad. Posteriormente ejecute poetry install.

### 🚨 Conflicto 2: Los assets (iconos/logos) no se cargan al mover la carpeta del proyecto
* Causa: Uso de rutas estáticas basadas en cadenas de texto (string).

* Solución: El pipeline implementa un módulo dinámico en src/crm_desktop/utils/paths.py que utiliza pathlib y detecta la propiedad sys.frozen. No requiere intervención manual y se autoadapta a rutas de Windows (C:\...) o Linux (/home/...).

### 🚨 Conflicto 3: Error de sintaxis al ejecutar 'make setup' en Windows
* Causa: La consola nativa de Windows (CMD/PowerShell) puede no interpretar comandos de make si no cuenta con un emulador de Makefiles.

* Solución: Puede ejecutar directamente los comandos mapeados en el archivo:
```Bash
poetry config virtualenvs.in-project true
poetry install
```