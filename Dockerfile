# ========================================================
# ETAPA 1: El Constructor (The Builder)
# ========================================================
FROM python:3.11-slim AS builder

WORKDIR /app

# Instalar dependencias del sistema necesarias para compilar ciertas librerías nativas
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Instalar Poetry de manera global dentro del contenedor
RUN pip install --no-cache-dir poetry

# Copiar solo los manifiestos maestros para aprovechar la caché de capas de Docker
COPY pyproject.toml poetry.lock ./

# Configurar Poetry para que NO cree un entorno virtual interno nuevo,
# sino que instale las librerías directamente en el Python global del contenedor.
# Usamos --no-root porque aún no copiamos el código fuente, optimizando el tiempo de construcción.
RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi --no-root --without dev

# ========================================================
# ETAPA 2: El Ejecutor Optimizado (The Runtime) - Logro "Ghost in the Machine"
# ========================================================
FROM python:3.11-slim AS runtime

WORKDIR /app

# Copiar los paquetes instalados en la etapa de construcción anterior
# (Logrando un contenedor final ultra ligero y sin herramientas de desarrollo)
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copiar la estructura de código fuente de nuestra aplicación
COPY src/ ./src
COPY .env.example ./.env

# Definir la variable de entorno por defecto
ENV CRM_ENV=production

# Punto de entrada por defecto al encender el contenedor
CMD ["python", "src/crm_desktop/main.py"]