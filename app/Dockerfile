FROM python:3.10-slim

# 1. Evita que Python guarde logs en memoria (Buffering)
# Esto hace que los logs salgan INSTANTÁNEAMENTE para que Filebeat los vea.
ENV PYTHONUNBUFFERED=1

# 2. Instalar CURL para el Healthcheck
# Las imágenes 'slim' NO traen curl, por lo que tu healthcheck fallaría sin esto.
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

# Crear usuario no root
RUN useradd -m appuser

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Cambiar a usuario no privilegiado
USER appuser

EXPOSE 5000

# Healthcheck
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s \
  CMD curl -f http://localhost:5000/ || exit 1
  # Nota: Asegúrate de que tu app tenga la ruta /health, si no usa /

# 3. COMANDO CORREGIDO PARA LOGS
# --access-logfile -  : Envía logs de acceso a stdout (Docker logs)
# --error-logfile -   : Envía logs de error a stderr (Docker logs)
CMD ["gunicorn", "-b", "0.0.0.0:5000", "--access-logfile", "-", "--error-logfile", "-", "app:app"]