import asyncio
import os
from typing import Any
from firebase_admin import auth, credentials, initialize_app
from firebase_admin.auth import ExpiredIdTokenError, UserRecord
from app.core.logger import setup_logger # Asegúrate de colocar tu logger aquí

logger = setup_logger("firebase")

class FirebaseAuth:
    def __init__(self):
        self.app = None
        self.lock = asyncio.Lock()
        # Leemos la ruta desde las variables de entorno
        self.credentials_path = os.getenv("FIREBASE_CREDENTIALS_PATH", "credenciales/firebase-sdk.json")

    async def start(self):
        async with self.lock:
            if not self.app:
                try:
                    cred = credentials.Certificate(self.credentials_path)
                    self.app = await asyncio.to_thread(initialize_app, credential=cred)
                    logger.info("FirebaseAuth client initialized and connected.")
                except Exception as e:
                    logger.error(f"Error initializing Firebase: {e}")
                    raise e

    async def stop(self):
        if self.app:
            self.app = None
            logger.info("FirebaseAuth client connection closed.")

    async def verify_token(self, token: str) -> dict[str, Any] | None:
        try:
            decoded_token = await asyncio.to_thread(auth.verify_id_token, token)
            return decoded_token
        except ExpiredIdTokenError:
            logger.warning("Firebase token has expired.")
            return None
        except Exception as exc:
            logger.error(f"Error verifying token: {exc}")
            return None

    async def get_user(self, user_id: str) -> UserRecord | None:
        try:
            user = await asyncio.to_thread(auth.get_user, user_id)
            return user
        except Exception as exc:
            logger.warning(f"Failed to fetch Firebase user ID: {exc}")
            return None

_client = FirebaseAuth()

def get_firebase() -> FirebaseAuth:
    return _client