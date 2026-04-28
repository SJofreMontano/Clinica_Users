from pydantic import BaseModel, EmailStr, Field
from enum import Enum
from typing import Optional

# Definimos los roles 
class UserRole(str, Enum):
    paciente = "paciente"
    medico = "medico"
    gestor = "gestor"

# Modelo base con los campos comunes
class UserBase(BaseModel):
    email: EmailStr = Field(..., description="Correo electrónico del usuario")
    nombre: str = Field(..., min_length=2, max_length=50, description="Nombre completo")
    rol: UserRole = Field(..., description="Rol del usuario en el sistema")

# Modelo para cuando la UI (Web/Móvil) manda datos para registrarse
class UserCreate(UserBase):
    password: str = Field(..., min_length=6, description="Contraseña (mínimo 6 caracteres)")
   

# Modelo de respuesta
class UserResponse(UserBase):
    uid: str = Field(..., description="ID único generado por Firebase")
    activo: bool = True

    class Config:
        from_attributes = True

# Modelos de login
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    uid: str
    email: str
    nombre: Optional[str] = None