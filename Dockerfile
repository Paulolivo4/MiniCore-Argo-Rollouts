FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Carga los datos de ejemplo en la base SQLite al arrancar el contenedor.
ENV INIT_DB=1

EXPOSE 8000

# Un solo proceso: evita que dos procesos siembren la base SQLite a la vez.
CMD ["gunicorn", "-b", "0.0.0.0:8000", "--workers", "1", "--threads", "4", "app:app"]
