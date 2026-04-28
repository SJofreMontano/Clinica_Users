from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.firebase import get_firebase, FirebaseAuth

security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    firebase: FirebaseAuth = Depends(get_firebase)
) -> dict:
    """
    Dependencia que extrae el token de la petición, lo valida con Firebase
    y retorna la información del usuario desencriptada.
    """
    token = credentials.credentials
    decoded_token = await firebase.verify_token(token)
    
    if not decoded_token:
        # Si el token expiró o es falso, bloqueamos la petición con un error 401
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado. Por favor, inicie sesión nuevamente.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return decoded_token

