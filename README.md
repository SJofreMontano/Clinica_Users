#  Backend Sistema Auth

Este proyecto es el núcleo del backend para la gestión de usuarios (Pacientes, Médicos y Gestores) de un sistema clínico. Está construido con **FastAPI** e integrado con **Firebase Authentication** para manejar un sistema de seguridad robusto basado en Roles (RBAC) mediante JWT y Custom Claims.

##  Arquitectura y Tecnologías
* **Framework:** FastAPI (Python)
* **Autenticación:** Firebase Admin SDK (JWT)
* **Validación de Datos:** Pydantic
* **Estructura:** Diseño orientado a dominio (separación clara entre Rutas, Servicios y Modelos).

---

##  Requisitos Previos

Para levantar este proyecto, necesitas:
1. **Python 3.10** o superior instalado en tu sistema.
2. **Proyecto en Firebase** creado con *Authentication* (Email/Password) habilitado.
3. Archivo **`firebase-sdk.json`** (Credenciales de la cuenta de servicio de Google Cloud).
4. **Web API Key** de Firebase (Para probar el endpoint de login interno).

---

## Guía de Instalación Rápida

### 1. Clonar el repositorio
```bash
git clone <URL_DE_TU_REPOSITORIO>
cd <NOMBRE_DE_LA_CARPETA
```

### 2. Entorno
```
python3 -m venv venv
source venv/bin/activate
```
### 3. Dependencias
```
pip install -r requirements.txt
```

### 4. Variables de entorno
```
.env de ejemplo

ENVIRONMENT=development
API_V1_STR=/api/v1

# Autenticación Firebase
FIREBASE_CREDENTIALS_PATH=credenciales/firebase-sdk.json
FIREBASE_WEB_API_KEY=tu_clave_api_web_de_firebase_aqui

```

### 5. Ejecucion
```
uvicorn app.main:app --reload

```