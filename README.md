# Django + React CRUD

Este repositorio contiene una **API REST construida con Django + Django REST Framework (DRF)** como backend, y una **SPA de React + Vite** como frontend. El proyecto implementa un CRUD de tareas (Tasks) con las operaciones básicas de crear, listar, leer, actualizar y eliminar.

---

## 📁 Estructura principal

- `django_crud_api/`: Proyecto Django principal con la configuración global y las URLs.
- `task/`: Aplicación Django que define el modelo `Task`, el serializador, el ViewSet y las rutas de la API.
- `client/`: Aplicación frontend creada con Vite + React + Tailwind (interfaz de usuario).
- `db.sqlite3`: Base de datos SQLite usada por Django.

---

## 🐍 Backend (Django + DRF)

### 📌 ¿Qué hay en el backend?
- `task/models.py`: Modelo `Task` con campos `title`, `description` y `done`.
- `task/serializers.py`: Serializador `TaskSerializer` para exponer los campos del modelo.
- `task/views.py`: ViewSet `TaskViewset` (ModelViewSet) que expone operaciones CRUD.
- `task/urls.py`: Enrutado de DRF bajo `/tasks/api/v1/`.
- `django_crud_api/settings.py`: Configuración del proyecto (incluye CORS, apps instaladas, middleware, DB).

### 🚀 Ejecutar el backend
1. Crear y activar un entorno virtual:
   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1
   ```
2. Instalar dependencias:
   ```powershell
   pip install -r requirements.txt
   ```
3. Aplicar migraciones:
   ```powershell
   python manage.py migrate
   ```
4. Ejecutar el servidor:
   ```powershell
   python manage.py runserver
   ```

El backend queda disponible en `http://localhost:8000/`.

---

## ⚛️ Frontend (React + Vite)

### 📌 ¿Qué hay en el frontend?
- `client/src/api/task.api.js`: Cliente Axios que consume la API de Django.
- `client/src/components/TaskList.jsx`: Lista las tareas obtenidas desde la API.
- `client/src/components/TaskCard.jsx`: Renderiza cada tarea individual.
- `client/src/pages/TasksPage.jsx`: Página que muestra `TaskList`.
- `client/src/pages/TaskFormPage.jsx`: Página para crear/editar tareas.
- `client/src/App.jsx`: Definición de rutas de React Router.

### 🚀 Ejecutar el frontend
1. Ir al directorio del cliente:
   ```bash
   cd client
   ```
2. Instalar dependencias:
   ```bash
   npm install
   ```
3. Ejecutar en modo desarrollo:
   ```bash
   npm run dev
   ```

El frontend queda disponible en `http://localhost:5173/`.

---

## 🧩 API REST

La API expone los siguientes endpoints (base `http://localhost:8000/tasks/api/v1/tasks/`):

- `GET  /` → Lista todas las tareas.
- `POST /` → Crea una tarea.
- `GET  /<id>/` → Obtiene los datos de una tarea.
- `PUT  /<id>/` → Actualiza una tarea.
- `DELETE /<id>/` → Elimina una tarea.


---

## 🧠 Modelo de datos (`Task`)

- `title`: `CharField` (texto corto).
- `description`: `TextField` (texto largo, opcional).
- `done`: `BooleanField` (tarea completada o no).

---

## 🔎 Notas importantes

- El frontend depende de que el backend esté corriendo en `http://localhost:8000`.
- La ruta principal para listar tareas en React es `/tasks`.
- Si se necesita cambiar el puerto del backend, actualizar también `client/src/api/task.api.js`.
