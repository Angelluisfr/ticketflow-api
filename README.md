# TicketFlow API

REST API para gestión de tickets IT — construida con FastAPI, PostgreSQL y Docker.
Implementa autenticación JWT, control de roles (admin / agent / user) y workflow completo de estados.

---

## Stack

| Capa | Tecnología |
|------|-----------|
| Backend | Python 3.11 · FastAPI |
| Base de datos | PostgreSQL 15 |
| Auth | JWT (python-jose · passlib/bcrypt) |
| ORM | SQLAlchemy 2 |
| Contenedores | Docker · Docker Compose |
| Docs | Swagger UI (automática) |

---

## Inicio rápido

### Con Docker Compose (recomendado)

```bash
git clone https://github.com/TU_USUARIO/ticketflow-api.git
cd ticketflow-api
cp .env.example .env
docker compose up --build
```

La API queda disponible en `http://localhost:8000`.
Documentación interactiva: `http://localhost:8000/docs`.

### Sin Docker (entorno local)

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configurar .env con tu DATABASE_URL local
cp .env.example .env

uvicorn app.main:app --reload
```

---

## Endpoints principales

### Autenticación

| Método | Ruta | Descripción |
|--------|------|-------------|
| POST | `/auth/register` | Registrar usuario |
| POST | `/auth/login` | Obtener token JWT |

### Tickets

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/tickets/` | Listar tickets (filtros: status, priority, assigned_to) |
| POST | `/tickets/` | Crear ticket |
| GET | `/tickets/{id}` | Detalle + comentarios |
| PATCH | `/tickets/{id}` | Actualizar estado, prioridad, asignado |
| DELETE | `/tickets/{id}` | Eliminar (solo admin) |
| POST | `/tickets/{id}/comments` | Agregar comentario |

### Usuarios

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/users/me` | Perfil del usuario autenticado |
| GET | `/users/` | Listar usuarios (solo admin) |

---

## Workflow de estados

```
open → in_progress → resolved → closed
```

Cualquier agente o admin puede avanzar el estado. El creador del ticket también puede actualizarlo.

---

## Roles

| Rol | Permisos |
|-----|----------|
| `user` | Crear tickets, comentar, ver sus propios tickets |
| `agent` | Ver y actualizar todos los tickets, comentar |
| `admin` | Todo lo anterior + eliminar tickets, listar usuarios |

---

## Estructura del proyecto

```
ticketflow-api/
├── app/
│   ├── main.py          # Entry point FastAPI
│   ├── config.py        # Variables de entorno
│   ├── database.py      # Conexión SQLAlchemy + get_db
│   ├── models/          # Modelos ORM (User, Ticket, Comment)
│   ├── schemas/         # Pydantic schemas (request/response)
│   ├── routers/         # Endpoints (auth, tickets, users)
│   └── auth/            # JWT utilities + dependencias
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

---

## Autor

Luis Fernando Angel Ramirez — [angelluisfernando9@gmail.com](mailto:angelluisfernando9@gmail.com)
