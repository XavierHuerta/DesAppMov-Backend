# Guía de Arquitectura: Proyecto `desappmov_backend`

Este documento sirve como una guía técnica para entender la arquitectura y el funcionamiento del proyecto `desappmov_backend`.

## 1. Visión General

El proyecto es un backend de API REST construido con **Django** y **Django Rest Framework (DRF)**. Su propósito principal es servir datos a una aplicación cliente (probablemente un frontend web o móvil) a través de endpoints JSON.

Utiliza una base de datos **MySQL** y un sistema de autenticación por tokens.

## 2. Tecnologías Clave

Las dependencias principales del proyecto se encuentran en `requirements.txt`:

- **Django**: El framework web principal.
- **djangorestframework (DRF)**: Para construir las APIs REST.
- **django-cors-headers**: Para gestionar las políticas de Cross-Origin Resource Sharing (CORS) y permitir peticiones desde el frontend.
- **pymysql**: El conector para la base de datos MySQL.
- **cryptography**: Para tareas de cifrado.

## 3. Estructura del Proyecto

El código fuente principal reside en la carpeta `web_movil_escolar_api`.

- **`settings.py`**: Archivo de configuración de Django. Define las apps instaladas, la configuración de la base de datos, la autenticación de DRF y las políticas de CORS (actualmente permite peticiones desde `http://localhost:4200`).
- **`models.py`**: Define los modelos de la base de datos.
- **`serializers.py`**: Define los "traductores" que convierten los modelos de Django a formato JSON para la API.
- **`views/`**: Contiene la lógica de la aplicación. Las vistas procesan las peticiones de los usuarios y devuelven una respuesta.
- **`urls.py`**: El archivo de enrutamiento principal. Mapea las URLs a las vistas correspondientes.

## 4. Modelos de Datos (La Base de Datos)

El proyecto utiliza el modelo `User` incorporado de Django y lo extiende con un modelo `Profiles`.

- **`User`**: Modelo de Django que gestiona la información básica de autenticación (username, password, email, etc.).
- **`Profiles`**: Un modelo que añade campos adicionales al usuario, como la fecha de creación y actualización. Se conecta con el modelo `User` a través de una `ForeignKey`.

A continuación se muestra un diagrama de la relación:

```mermaid
erDiagram
    User {
        int id PK
        string username
        string first_name
        string last_name
        string email
        string password
    }
    Profiles {
        bigint id PK
        int user_id FK
        datetime creation
        datetime update
    }
    User ||--o{ Profiles : "tiene"
```

## 5. Serializers (Traducción de Datos)

Los serializers definen qué campos de los modelos se incluirán en la respuesta de la API.

- **`UserSerializer`**: Serializa el modelo `User`, exponiendo los campos `id`, `first_name`, `last_name` y `email`.
- **`ProfilesSerializer`**: Serializa el modelo `Profiles` e incluye el `UserSerializer` anidado para mostrar también la información del usuario.

## 6. Vistas (La Lógica de Negocio)

Las vistas están separadas por funcionalidad en el directorio `views/`:

- **`views/auth.py`**:
    - `CustomAuthToken`: Gestiona el **login**. Recibe credenciales y devuelve los datos del usuario junto con un token de autenticación.
    - `Logout`: Gestiona el **logout**, invalidando el token del usuario.
- **`views/users.py`**:
    - `UsersView`: Gestiona la **creación de nuevos usuarios** (`POST`).
    - `Userme`: Un endpoint pensado para que el usuario autenticado obtenga su propio perfil (actualmente sin implementar).

## 7. Autenticación

El sistema utiliza autenticación por token. El cliente debe enviar el token en la cabecera `Authorization` de cada petición.

- **Clase de Autenticación**: `BearerTokenAuthentication` en `models.py`.
- **Formato de Cabecera**: `Authorization: Bearer <token>`

## 8. Rutas y Endpoints (El Mapa de la API)

El archivo `web_movil_escolar_api/urls.py` define los endpoints de la API.

**¡ADVERTENCIA IMPORTANTE!**
Actualmente, el archivo de rutas está **incompleto**. Solo se han definido las siguientes rutas:

- `/admin/`: Panel de administración de Django.
- `/api-auth/`: Rutas de login/logout para la interfaz de DRF.
- `/api/version/`: Una vista de ejemplo para obtener la versión.

Las vistas para login, logout y creación de usuarios (`CustomAuthToken`, `Logout`, `UsersView`) **NO están conectadas a ninguna URL**. Para que la API sea funcional, estas vistas deben ser añadidas al `urlpatterns` en `urls.py`.

## 9. Diagrama de Flujo de Petición (Ejemplo: Login)

Así es como funcionaría una petición de login si la ruta estuviera configurada:

```mermaid
sequenceDiagram
    participant Client
    participant Django (urls.py)
    participant CustomAuthToken (views.py)
    participant UserSerializer
    participant Database

    Client->>Django (urls.py): POST /api/login/ (ruta hipotética)
    Note right of Django (urls.py): La ruta coincide y llama a la vista
    Django (urls.py)->>CustomAuthToken (views.py): post(request)
    CustomAuthToken (views.py)->>UserSerializer: Valida usuario y contraseña
    UserSerializer->>Database: Consulta User
    Database-->>UserSerializer: Devuelve datos del usuario
    UserSerializer-->>CustomAuthToken (views.py): Usuario validado
    CustomAuthToken (views.py)->>Database: Crea o recupera el Token
    Database-->>CustomAuthToken (views.py): Devuelve Token
    CustomAuthToken (views.py)-->>Client: Response 200 OK (datos de usuario + token)
```

## 10. Pasos para Empezar

1.  **Crear y activar un entorno virtual**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    ```
2.  **Instalar dependencias**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configurar la base de datos**: Asegúrate de que el archivo `my.cnf` tenga las credenciales correctas para tu base de datos MySQL.
4.  **Ejecutar migraciones**:
    ```bash
    python manage.py migrate
    ```
5.  **Iniciar el servidor de desarrollo**:
    ```bash
    python manage.py runserver
    ```
    El servidor estará disponible en `http://127.0.0.1:8000`.
