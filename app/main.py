from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import tickets, users, auth

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="TicketFlow API",
    description="Sistema de gestión de tickets IT - REST API con autenticación JWT, roles y workflow de estados.",
    version="1.0.0",
    contact={"name": "Luis Fernando Angel", "email": "angelluisfernando9@gmail.com"},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["Autenticación"])
app.include_router(users.router, prefix="/users", tags=["Usuarios"])
app.include_router(tickets.router, prefix="/tickets", tags=["Tickets"])


@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "app": "TicketFlow API", "version": "1.0.0"}
