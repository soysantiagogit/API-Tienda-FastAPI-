# API Tienda FastAPI 🛒

API REST desarrollada con **FastAPI** y **SQLAlchemy** que simula el backend de una tienda. Permite gestionar productos, clientes y ventas, con persistencia en una base de datos SQL (SQLite).

## 🚀 Tecnologías utilizadas

- **Python 3**
- **FastAPI** — framework para construir la API
- **SQLAlchemy** — ORM para conectar con la base de datos
- **SQLite** — base de datos
- **Pydantic** — validación de datos
- **Uvicorn** — servidor ASGI

## 📋 Funcionalidades

### Productos
- `GET /productos` — listar todos los productos
- `GET /productos/{id}` — buscar un producto por id
- `POST /productos` — agregar un nuevo producto
- `PUT /productos/{id}` — actualizar un producto existente
- `DELETE /productos/{id}` — eliminar un producto

### Clientes
- `GET /clientes` — listar todos los clientes
- `GET /clientes/{id}` — buscar un cliente por id
- `POST /clientes` — agregar un nuevo cliente
- `PUT /clientes/{id}` — actualizar un cliente existente
- `DELETE /clientes/{id}` — eliminar un cliente

### Ventas
- `GET /ventas` — listar todas las ventas
- `POST /ventas` — registrar una nueva venta (valida que el cliente y el producto existan antes de guardarla)

## 📂 Estructura del proyecto

```
tienda/
├── main.py        # Endpoints de la API
├── models.py       # Tablas de la base de datos (SQLAlchemy)
├── database.py     # Configuración de la conexión a SQL
└── tienda.db        # Base de datos SQLite (se genera automáticamente)
```

## ⚙️ Instalación y uso

1. Cloná el repositorio:
   ```bash
   git clone https://github.com/soysantiagogit/api-tienda-fastapi.git
   cd api-tienda-fastapi
   ```

2. Instalá las dependencias:
   ```bash
   pip install fastapi uvicorn sqlalchemy
   ```

3. Corré el servidor:
   ```bash
   python -m uvicorn main:app --reload
   ```

4. Abrí la documentación interactiva (Swagger UI) en el navegador:
   ```
   http://127.0.0.1:8000/docs
   ```

   Desde ahí podés probar todos los endpoints directamente.

## 🧠 Aprendizajes aplicados en este proyecto

- Creación de una API REST con FastAPI
- Uso de los 4 métodos HTTP principales: GET, POST, PUT, DELETE
- Validación de datos con Pydantic
- Conexión a una base de datos SQL con SQLAlchemy (ORM)
- Manejo de errores con `HTTPException` y códigos de estado HTTP
- Organización de un proyecto backend en varios archivos

## 📌 Posibles mejoras futuras

- Autenticación de usuarios con JWT
- Relaciones entre tablas usando `ForeignKey` y `relationship` de SQLAlchemy
- Tests automatizados
- Despliegue en un servicio en la nube

---

Proyecto desarrollado como parte de mi proceso de aprendizaje en desarrollo backend con Python. 🐍
