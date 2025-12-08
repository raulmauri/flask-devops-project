FROM python:3.10-slim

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
#HEALTHCHECK CMD curl -f http://localhost:5000 || exit 1

HEALTHCHECK --interval=30s --timeout=3s --start-period=10s \
  CMD curl -f http://localhost:5000/ || exit 1

CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]