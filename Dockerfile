FROM python:3.11

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Instalar netcat para verificar conexión a PostgreSQL
RUN apt-get update && apt-get install -y netcat-traditional && rm -rf /var/lib/apt/lists/*

WORKDIR /code

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Hacer los scripts ejecutables
RUN chmod +x entrypoint.sh entrypoint-dev.sh

# Usar el script de entrada por defecto
ENTRYPOINT ["./entrypoint.sh"]
