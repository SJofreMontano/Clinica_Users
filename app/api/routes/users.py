from fastapi import APIRouter, Depends, status
from app.api.dependencies import get_current_user
from app.models.user import UserCreate, UserResponse, LoginRequest, LoginResponse
from app.services import user_service
from typing import Any


router = APIRouter()


@router.post("/login", response_model=LoginResponse)
async def login(login_data: LoginRequest):
    """
    Autentica un usuario con email y contraseña. Retorna el Bearer token de Firebase.
    """
    return await user_service.login_user(login_data)


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register_user(user_in: UserCreate):
    """
    Endpoint público para registrar un nuevo usuario (Paciente, Médico o Gestor).
    """
    # Llamamos a nuestra capa de servicio
    new_user = await user_service.create_user_in_firebase(user_in)
    return new_user


@router.get("/me")
async def read_user_me(current_user: Any = Depends(get_current_user)):
    """
    Este endpoint verifica el token JWT enviado en la cabecera 'Authorization'
    y retorna la información que Firebase tiene del usuario.
    """
    return {
        "uid": current_user.get("uid"),
        "email": current_user.get("email"),
        "name": current_user.get("name"),
        "rol": current_user.get("rol", "sin_rol"), 
        "auth_provider": current_user.get("firebase", {}).get("sign_in_provider")
    }
