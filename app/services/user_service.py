import asyncio
import os
import requests as http_requests
from fastapi import HTTPException, status
from firebase_admin import auth
from firebase_admin._auth_utils import EmailAlreadyExistsError
from app.models.user import UserCreate, UserResponse, LoginRequest, LoginResponse

async def create_user_in_firebase(user_data: UserCreate) -> UserResponse:
    """
    Recibe los datos validados por Pydantic, crea el usuario en Firebase Auth
    y le asigna su rol (paciente, medico, gestor).
    """
    try:
        # 1. Ejecutamos la creación en un hilo separado para no bloquear FastAPI
        user_record = await asyncio.to_thread(
            auth.create_user,
            email=user_data.email,
            password=user_data.password,
            display_name=user_data.nombre
        )

        # 2. Asignamos el Rol (Custom Claim) al usuario en Firebase
        # Así, cada vez que el usuario inicie sesión, su token dirá si es médico o paciente
        await asyncio.to_thread(
            auth.set_custom_user_claims, 
            user_record.uid, 
            {'rol': user_data.rol.value}
        )

        # 3. Retornamos la respuesta
        return UserResponse(
            email=user_data.email,
            nombre=user_data.nombre,
            rol=user_data.rol,
            uid=user_record.uid,
            activo=True
        )
        
    except EmailAlreadyExistsError:
        # Si el correo ya existe, lanzamos un error 400
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Este correo electrónico ya está registrado."
        )
    except Exception as e:
        # Cualquier otro error
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error interno al crear el usuario: {str(e)}"
        )


async def login_user(login_data: LoginRequest) -> LoginResponse:
    """
    Autentica al usuario contra Firebase REST API y retorna el ID token JWT.
    """
    api_key = os.getenv("FIREBASE_WEB_API_KEY")
    if not api_key:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Configuración de Firebase incompleta en el servidor."
        )

    def _call_firebase_rest():
        url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={api_key}"
        return http_requests.post(url, json={
            "email": login_data.email,
            "password": login_data.password,
            "returnSecureToken": True
        }, timeout=10)

    response = await asyncio.to_thread(_call_firebase_rest)
    data = response.json()

    if response.status_code != 200:
        error_message = data.get("error", {}).get("message", "")
        if error_message in ("EMAIL_NOT_FOUND", "INVALID_PASSWORD", "INVALID_LOGIN_CREDENTIALS"):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciales inválidas."
            )
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error de autenticación: {error_message}"
        )

    return LoginResponse(
        access_token=data["idToken"],
        uid=data["localId"],
        email=data["email"],
        nombre=data.get("displayName")
    )