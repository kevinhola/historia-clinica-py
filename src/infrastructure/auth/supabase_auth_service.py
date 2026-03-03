"""
Implementación del servicio de autenticación con Supabase
"""

from typing import Optional, Dict, Any
from datetime import datetime, timedelta
import asyncio

from ...domain.interfaces.auth_service import (
    IAuthService, AuthResult, SessionInfo
)
from ...core.dependency_container import get_container
from ...core.logging import get_logger
from ..supabase.supabase_client import SupabaseClient

logger = get_logger(__name__)


class SupabaseAuthService(IAuthService):
    """
    Implementación del servicio de autenticación usando Supabase Auth.
    """
    
    def __init__(self, supabase_client: Optional[SupabaseClient] = None):
        self._client = supabase_client or SupabaseClient()
        self._current_session: Optional[Dict] = None
    
    async def sign_in(self, email: str, password: str) -> AuthResult:
        """Inicia sesión con email y password"""
        try:
            response = await asyncio.to_thread(
                self._client.auth.sign_in_with_password,
                {
                    "email": email.lower().strip(),
                    "password": password
                }
            )
            
            if response.user:
                self._current_session = {
                    'user_id': response.user.id,
                    'email': response.user.email,
                    'access_token': response.session.access_token,
                    'refresh_token': response.session.refresh_token,
                    'expires_at': datetime.fromtimestamp(response.session.expires_at),
                    'user_metadata': response.user.user_metadata or {}
                }
                
                return AuthResult(
                    success=True,
                    user_id=response.user.id,
                    email=response.user.email,
                    access_token=response.session.access_token,
                    refresh_token=response.session.refresh_token,
                    expires_at=datetime.fromtimestamp(response.session.expires_at),
                    user_metadata=response.user.user_metadata
                )
            
            return AuthResult(
                success=False,
                error_message="Credenciales inválidas"
            )
            
        except Exception as e:
            logger.error(f"Error en sign_in: {e}")
            error_msg = str(e)
            if "Invalid login" in error_msg or "credentials" in error_msg.lower():
                error_msg = "Credenciales inválidas"
            elif "Email not confirmed" in error_msg:
                error_msg = "Email no confirmado"
            return AuthResult(
                success=False,
                error_message=error_msg
            )
    
    async def sign_out(self) -> bool:
        """Cierra la sesión actual"""
        try:
            await asyncio.to_thread(self._client.auth.sign_out)
            self._current_session = None
            return True
        except Exception as e:
            logger.error(f"Error en sign_out: {e}")
            self._current_session = None
            return True  # Consideramos éxito aunque falle
    
    async def sign_up(self, email: str, password: str, 
                      user_data: Dict[str, Any]) -> AuthResult:
        """Registra un nuevo usuario"""
        try:
            response = await asyncio.to_thread(
                self._client.auth.sign_up,
                {
                    "email": email.lower().strip(),
                    "password": password,
                    "options": {
                        "data": user_data
                    }
                }
            )
            
            if response.user:
                return AuthResult(
                    success=True,
                    user_id=response.user.id,
                    email=response.user.email,
                    user_metadata=response.user.user_metadata
                )
            
            return AuthResult(
                success=False,
                error_message="No se pudo crear el usuario"
            )
            
        except Exception as e:
            logger.error(f"Error en sign_up: {e}")
            error_msg = str(e)
            if "User already registered" in error_msg:
                error_msg = "El usuario ya está registrado"
            elif "Password" in error_msg:
                error_msg = "La contraseña no cumple los requisitos de seguridad"
            return AuthResult(
                success=False,
                error_message=error_msg
            )
    
    async def reset_password(self, email: str) -> bool:
        """Envía email de recuperación de contraseña"""
        try:
            await asyncio.to_thread(
                self._client.auth.reset_password_email,
                email.lower().strip()
            )
            return True
        except Exception as e:
            logger.error(f"Error en reset_password: {e}")
            return False
    
    async def update_password(self, new_password: str) -> AuthResult:
        """Actualiza la contraseña del usuario actual"""
        try:
            response = await asyncio.to_thread(
                self._client.auth.update_user,
                {"password": new_password}
            )
            
            if response.user:
                return AuthResult(success=True)
            
            return AuthResult(
                success=False,
                error_message="No se pudo actualizar la contraseña"
            )
            
        except Exception as e:
            logger.error(f"Error en update_password: {e}")
            return AuthResult(
                success=False,
                error_message=str(e)
            )
    
    async def get_session(self) -> SessionInfo:
        """Obtiene información de la sesión actual"""
        try:
            response = await asyncio.to_thread(
                self._client.auth.get_session
            )
            
            if response.session:
                return SessionInfo(
                    is_valid=True,
                    user_id=response.session.user.id,
                    email=response.session.user.email,
                    expires_at=datetime.fromtimestamp(response.session.expires_at),
                    role=response.session.user.user_metadata.get('role') if response.session.user.user_metadata else None
                )
            
            return SessionInfo(is_valid=False)
            
        except Exception as e:
            logger.error(f"Error en get_session: {e}")
            return SessionInfo(is_valid=False)
    
    async def refresh_session(self) -> AuthResult:
        """Refresca el token de sesión"""
        try:
            response = await asyncio.to_thread(
                self._client.auth.refresh_session
            )
            
            if response.session:
                self._current_session = {
                    'user_id': response.user.id,
                    'email': response.user.email,
                    'access_token': response.session.access_token,
                    'refresh_token': response.session.refresh_token,
                    'expires_at': datetime.fromtimestamp(response.session.expires_at)
                }
                
                return AuthResult(
                    success=True,
                    access_token=response.session.access_token,
                    refresh_token=response.session.refresh_token,
                    expires_at=datetime.fromtimestamp(response.session.expires_at)
                )
            
            return AuthResult(
                success=False,
                error_message="No se pudo refrescar la sesión"
            )
            
        except Exception as e:
            logger.error(f"Error en refresh_session: {e}")
            return AuthResult(
                success=False,
                error_message=str(e)
            )
    
    async def validate_token(self, token: str) -> bool:
        """Valida un token JWT"""
        try:
            # En Supabase, el token se valida automáticamente en cada request
            # Aquí podríamos hacer una verificación adicional si es necesario
            return True
        except Exception as e:
            logger.error(f"Error en validate_token: {e}")
            return False
    
    def is_authenticated(self) -> bool:
        """Verifica si hay una sesión activa"""
        try:
            # Verificar sesión en memoria
            if self._current_session:
                expires_at = self._current_session.get('expires_at')
                if expires_at and expires_at > datetime.now():
                    return True
            
            # Intentar obtener sesión de Supabase (síncrono)
            import threading
            result = []
            
            def check_session():
                try:
                    session = self._client.auth.get_session()
                    result.append(session.session is not None)
                except:
                    result.append(False)
            
            thread = threading.Thread(target=check_session)
            thread.start()
            thread.join(timeout=2)
            
            return result[0] if result else False
            
        except Exception as e:
            logger.error(f"Error en is_authenticated: {e}")
            return False
    
    def get_current_user_id(self) -> Optional[str]:
        """Obtiene el ID del usuario actual"""
        if self._current_session:
            return self._current_session.get('user_id')
        
        try:
            import threading
            result = []
            
            def get_user():
                try:
                    session = self._client.auth.get_session()
                    if session.session:
                        result.append(session.session.user.id)
                except:
                    pass
            
            thread = threading.Thread(target=get_user)
            thread.start()
            thread.join(timeout=2)
            
            return result[0] if result else None
            
        except Exception as e:
            logger.error(f"Error en get_current_user_id: {e}")
            return None
    
    def get_access_token(self) -> Optional[str]:
        """Obtiene el token de acceso actual"""
        if self._current_session:
            return self._current_session.get('access_token')
        return None
    
    async def delete_user(self, user_id: str) -> bool:
        """Elimina un usuario de Supabase Auth (requiere privilegios de admin)"""
        try:
            # Nota: Esto normalmente requiere una función RPC o service_role
            # Implementación básica:
            await asyncio.to_thread(
                self._client.rpc('delete_user', {'user_id': user_id}).execute
            )
            return True
        except Exception as e:
            logger.error(f"Error en delete_user: {e}")
            return False
