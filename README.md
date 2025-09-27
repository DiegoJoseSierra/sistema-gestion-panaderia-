# Sistema de Gestión de Productos de Panadería

API REST desarrollada con FastAPI para gestionar el catálogo de productos de una panadería, utilizando PostgreSQL como base de datos y SQLAlchemy como ORM.

## 🚀 Características

- **API REST completa** con operaciones CRUD
- **Validación robusta** con Pydantic
- **Base de datos PostgreSQL** con SQLAlchemy ORM
- **Migraciones automáticas** con Alembic
- **Documentación automática** con Swagger/OpenAPI
- **Tests unitarios** con pytest
- **Validaciones de negocio** para SKU único, precios y categorías

## 📋 Requisitos

- Python 3.8+
- PostgreSQL 12+
- pip

## 🛠️ Instalación

1. **Clonar el repositorio**
```bash
git clone <repository-url>
cd panaderia-api
```

2. **Instalar dependencias**
```bash
make install
# o
pip install -r requirements.txt
```

3. **Configurar base de datos**
```sql
-- Crear bases de datos
CREATE DATABASE panaderia_db;
CREATE DATABASE panaderia_test;
```

4. **Ejecutar migraciones**
```bash
make migrate
# o
alembic upgrade head
```

5. **Ejecutar la aplicación**
```bash
make run
# o
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## 📚 Documentación de la API

Una vez ejecutando la aplicación, la documentación interactiva estará disponible en:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🧪 Testing

```bash
# Ejecutar todos los tests
make test

# Ejecutar tests con cobertura
make test-coverage

# Ejecutar tests específicos
pytest tests/test_productos.py -v
```

## 📊 Endpoints Disponibles

### Productos

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/api/v1/productos/` | Crear nuevo producto |
| GET | `/api/v1/productos/` | Listar productos (con paginación) |
| GET | `/api/v1/productos/{id}` | Obtener producto por ID |
| PUT | `/api/v1/productos/{id}` | Actualizar producto |
| DELETE | `/api/v1/productos/{id}` | Eliminar producto |

### Otros

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Información de la API |
| GET | `/health` | Health check |

## 📝 Modelo de Datos

### Producto

| Campo | Tipo | Restricciones |
|-------|------|---------------|
| `id` | Integer | Auto-incremental, PK |
| `nombre` | String(150) | Obligatorio |
| `sku` | String(20) | Único, obligatorio |
| `categoria` | Enum | "Pan", "Pastelería", "Bebidas", "Otros" |
| `precio_unitario` | Float | > 0, máximo 2 decimales |
| `stock` | Integer | >= 0 |
| `disponible` | Boolean | Por defecto True |
| `fecha_registro` | DateTime | Automático (NOW) |
| `fecha_actualizacion` | DateTime | Automático en update |

## 🔧 Comandos Útiles

```bash
# Ver ayuda
make help

# Instalar dependencias
make install

# Ejecutar tests
make test

# Ejecutar aplicación
make run

# Crear nueva migración
make create-migration

# Limpiar archivos temporales
make clean

# Configurar entorno de desarrollo
make setup
```

## 📋 Datos de Prueba

La API incluye datos de ejemplo:

```json
[
  {
    "nombre": "Pan Francés",
    "sku": "PAN-0001",
    "categoria": "Pan",
    "precio_unitario": 1.25,
    "stock": 120,
    "disponible": true
  },
  {
    "nombre": "Croissant",
    "sku": "PAS-0101",
    "categoria": "Pastelería",
    "precio_unitario": 2.75,
    "stock": 60,
    "disponible": true
  }
]
```

## 🏗️ Arquitectura del Proyecto

```
panaderia-api/
├── app/
│   ├── __init__.py
│   ├── main.py              # Aplicación FastAPI
│   ├── database.py          # Configuración de BD
│   ├── models.py            # Modelos SQLAlchemy
│   ├── schemas.py           # Esquemas Pydantic
│   ├── crud.py              # Operaciones CRUD
│   └── routes.py            # Rutas de la API
├── alembic/                 # Migraciones de BD
├── tests/                   # Tests unitarios
├── requirements.txt         # Dependencias
├── alembic.ini             # Configuración Alembic
├── Makefile                # Comandos útiles
└── README.md               # Documentación
```

## 🔍 Validaciones de Negocio

- **SKU único**: No se permiten SKUs duplicados
- **Precio válido**: Debe ser mayor a 0 con máximo 2 decimales
- **Stock válido**: Debe ser >= 0
- **Categoría válida**: Solo valores permitidos del enum
- **Nombre obligatorio**: Máximo 150 caracteres

## 🚨 Códigos de Error

- **400**: Error de validación (SKU duplicado, datos inválidos)
- **404**: Recurso no encontrado
- **422**: Error de validación de datos (Pydantic)

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

## 👨‍💻 Autor

Desarrollado como parte del Parcial 2 de Análisis de Sistemas.
