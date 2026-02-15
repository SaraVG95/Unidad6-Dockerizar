# Imagen base oficial de Python
FROM python:3.11-slim

# Crear carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copiar requirements primero
COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del proyecto
COPY . .

# Exponer puerto 5000
EXPOSE 5000

# Comando para arrancar la app
CMD ["python", "app.py"]
