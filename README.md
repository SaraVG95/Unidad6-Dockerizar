# 🐾 App Web CRUD – Gestión de Animales

Aplicación web desarrollada para la asignatura de Python cuyo objetivo es aprender a trabajar con Flask, MongoDB y Docker utilizando arquitectura de microservicios.

El proyecto consiste en un sistema CRUD completo para la gestión de animales almacenados en MongoDB, incluyendo sistema de autenticación de usuarios.

---

## 🎯 Objetivos del proyecto

- Desarrollar una aplicación web CRUD completa con Flask.
- Conectar Flask con MongoDB mediante PyMongo.
- Implementar formularios validados con WTForms.
- Aplicar herencia de plantillas con Jinja2.
- Diseñar una interfaz moderna con TailwindCSS.
- Implementar sistema de registro y login con sesiones.
- Dockerizar toda la aplicación mediante docker-compose.

---

## 🛠️ Tecnologías utilizadas

- Python 3
- Flask
- MongoDB
- PyMongo
- Flask-WTF
- Jinja2
- Tailwind CSS
- Docker
- Docker Compose
- Werkzeug (hash de contraseñas)

---

## 🧱 Arquitectura del proyecto

El sistema está compuesto por tres servicios definidos en docker-compose.yml:

- mongodb → Base de datos MongoDB.
- mongo-express → Interfaz gráfica para visualizar la base de datos.
- flaskapp → Aplicación web Flask.

Todos los servicios están orquestados mediante Docker Compose.

---

## 📂 Funcionalidades principales

### 🐾 Gestión de animales (CRUD)

- Crear nuevos animales.
- Listar todos los animales.
- Editar animales existentes.
- Eliminar animales.
- Mostrar estadísticas por tipo (mamíferos, aves, reptiles y peces).

### 🔐 Sistema de autenticación

- Registro de usuarios.
- Login con contraseña cifrada.
- Gestión de sesión con Flask.
- Protección de rutas mediante decorador login_required.
- Logout de usuario.

Los usuarios no autenticados solo pueden visualizar el listado.

---

## 🗂️ Estructura de plantillas

El proyecto utiliza herencia de plantillas con Jinja2:

- base.html → Plantilla principal con navbar, footer y bloques.
- inicio.html → Panel principal con estadísticas.
- read.html → Listado de animales.
- add.html → Formulario de creación.
- update.html → Formulario de edición.
- remove.html → Confirmación de eliminación.
- register.html → Registro de usuario.
- login.html → Inicio de sesión.

---

## 🔐 Seguridad

- Las contraseñas se almacenan cifradas mediante generate_password_hash.
- Se validan las credenciales con check_password_hash.
- Se utiliza SECRET_KEY como variable de entorno.
- Las rutas sensibles están protegidas con un decorador personalizado.

---

## 🐳 Dockerización

La aplicación se ejecuta mediante:

docker compose up --build

Variables de entorno utilizadas:

- MONGO_URI
- SECRET_KEY
- Credenciales de MongoDB
- Credenciales de Mongo Express

---

## 🚀 Cómo ejecutar el proyecto

1. Clonar el repositorio.
2. Crear archivo .env con las variables necesarias.
3. Ejecutar:

docker compose up --build

4. Acceder a:

Aplicación Flask → http://localhost:5000  
Mongo Express → http://localhost:8081  

---

## 🎓 Contexto académico

Proyecto realizado dentro del Grado Superior de Desarrollo de Aplicaciones Web (DAW), en la asignatura de Python, como práctica final sobre integración de tecnologías backend e infraestructura con Docker.

---

## 👩‍💻 Autora

Sara Valdivieso Godoy  
Estudiante de Desarrollo de Aplicaciones Web
