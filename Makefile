.PHONY: setup update clean test

# Comando principal: Configura todo desde cero
setup:
	@echo "🛡️ [The Architect's Forge] Iniciando la forja del entorno..."
	@python -c "import poetry" 2>/dev/null || (echo "⚠️ Poetry no está instalado globalmente. Instalando via pip..." && pip install poetry)
	@echo "⚙️ Configurando Poetry para usar el .venv local..."
	poetry config virtualenvs.in-project true
	@echo "📦 Instalando dependencias de desarrollo y producción..."
	poetry install
	@echo "🚀 ¡Entorno forjado con éxito! Usa 'poetry run python src/crm_desktop/main.py' para ejecutar."

# Simula la actualización de seguridad del Paso 3
update:
	@echo "🔄 Actualizando dependencias críticas de forma segura..."
	poetry update

# Ejecuta las pruebas de conectividad
test:
	@echo "🧪 Ejecutando pruebas unitarias de infraestructura..."
	poetry run pytest

# Limpia los archivos temporales de Python
clean:
	@echo "🧹 Limpiando caché y archivos temporales..."
	rm -rf `find . -name __pycache__`
	rm -rf .pytest_cache
	rm -rf .ruff_cache