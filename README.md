# Desappmov Backend

Este es el backend para la aplicación escolar `desappmov`, construido con **Django** y **Django Rest Framework (DRF)**. Proporciona una API REST para la gestión de usuarios, alumnos, maestros y administradores.

## 📋 Características

- API RESTful completa.
- Autenticación por Token.
- Gestión de usuarios con roles (Alumno, Maestro, Administrador).
- Soporte para base de datos MySQL.
- Configuración lista para Docker.

## 🚀 Requisitos Previos

- Python 3.10 o superior
- MySQL (o un contenedor Docker de MySQL)
- `pip` (gestor de paquetes de Python)

## 🛠️ Instalación y Configuración Local

1. **Clonar el repositorio:**

   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd desappmov_backend
   ```

2. **Crear y activar un entorno virtual:**

   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En macOS/Linux:
   source venv/bin/activate
   ```

3. **Instalar dependencias:**

   Necesitarás las librerías de desarrollo de MySQL instaladas en tu sistema (por ejemplo, `libmysqlclient-dev` en Ubuntu).

   ```bash
   pip install -r requirements.txt
   ```

4. **Variables de Entorno:**

   El proyecto utiliza variables de entorno para la configuración sensible. Puedes configurarlas en tu sistema o crear un archivo `.env` (si añades `django-dotenv` o similar, aunque por defecto usa `os.getenv`).

   Las variables principales en `settings.py` son:

   | Variable | Descripción | Valor por defecto |
   | :--- | :--- | :--- |
   | `DB_NAME` | Nombre de la base de datos | `web_movil_escolar_db` |
   | `DB_USER` | Usuario de MySQL | `root` |
   | `DB_PASSWORD` | Contraseña de MySQL | *(vacío)* |
   | `DB_HOST` | Host de la base de datos | `127.0.0.1` |
   | `DB_PORT` | Puerto de MySQL | `3306` |

5. **Configuración de la Base de Datos (MySQL):**

   Asegúrate de tener un servidor MySQL corriendo y crea la base de datos:

   ```sql
   CREATE DATABASE web_movil_escolar_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

6. **Migraciones:**

   Aplica las migraciones para crear las tablas:

   ```bash
   python manage.py migrate
   ```

7. **Cargar Datos Iniciales (Opcional):**

   El proyecto incluye un script y un CSV para cargar datos de prueba.

   ```bash
   python cargar_datos.py
   ```

## ▶️ Ejecutar el Servidor

Inicia el servidor de desarrollo de Django:

```bash
python manage.py runserver
```

La API estará disponible en `http://127.0.0.1:8000/`.

## 🐳 Docker

El proyecto incluye un `Dockerfile` para facilitar el despliegue.

1. **Construir la imagen:**

   ```bash
   docker build -t desappmov-backend .
   ```

2. **Ejecutar el contenedor:**

   *(Nota: Asegúrate de que el contenedor pueda ver tu base de datos MySQL. Si usas `host.docker.internal` o una red de Docker, ajusta `DB_HOST`.)*

   ```bash
   docker run -d -p 8000:8000 --env DB_HOST=host.docker.internal desappmov-backend
   ```

## ☁️ Despliegue (Google App Engine)

El proyecto incluye configuración para GAE en `app.yaml` y un script de despliegue `deploy.sh`.

```bash
./deploy.sh
```

## 📚 Documentación de Arquitectura

Para más detalles sobre la estructura del código, modelos y flujo de datos, consulta la [Guía de Arquitectura](GUIA_DE_ARQUITECTURA.md).
