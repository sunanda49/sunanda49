from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
import firebase_admin
from firebase_admin import auth as firebase_auth

class FirebaseAuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Bypass auth for public routes if needed
        if request.url.path in ["/health", "/public"]:
            return await call_next(request)

        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")

        id_token = auth_header.split("Bearer ")[1]
        try:
            decoded_token = firebase_auth.verify_id_token(id_token)
            request.state.user = decoded_token  # attach user to request
        except Exception as e:
            raise HTTPException(status_code=401, detail="Invalid or expired token")

        return await call_next(request)
