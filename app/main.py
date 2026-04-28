from contextlib import asynccontextmanager
from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv()
from app.core.firebase import get_firebase
from app.api.routes import users

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Lógica de inicio: Conectar Firebase
    firebase_client = get_firebase()
    await firebase_client.start()
    yield
    # Lógica de cierre: Desconectar Firebase
    await firebase_client.stop()

app = FastAPI(
    title="API de Autenticación Clínica",
    description="Backend para gestión de usuarios (Pacientes/Médicos) con Firebase",
    version="1.0.0",
    lifespan=lifespan
)

# Inclusión de rutas
app.include_router(users.router, prefix="/api/v1/users", tags=["Users"])

@app.get("/", tags=["General"])
async def root():
    return {"message": "API activa y conectada a Firebase"}