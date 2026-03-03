"""
Interfaz del servicio de autenticación
"""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
from dataclasses import dataclass
from datetime import datetime


@dataclass
class AuthResult:
    """Resultado de autenticación"""
    success: bool
    user_id: Optional[str] = None
    email: Optional[str] = None
    access_token: Optional[str] = None
    refresh_token: Optional[str] = None
    expires_at: Optional[datetime] = None
    error_message: Optional[str] = None
    user_metadata: Optional[Dict[str, Any]] = None


@dataclass
class SessionInfo:
    """Información de sesión"""
    is_valid: bool
    user_id: Optional[str] = None
    email: Optional[str] = None
    expires_at: Optional[datetime] = None
    role: Optional[str] = None


class IAuthService(ABC):
    """
    Contrato para el servicio de autenticación.
    Abstrae la implementación específica (Supabase Auth, etc.)
    """
    
    @abstractmethod
    async def sign_in(self, email: str, password: str) -> AuthResult:
        """Inicia sesión con email y password"""
        pass
    
    @abstractmethod
    async def sign_out(self) -> bool:
        """Cierra la sesión actual"""
        pass
    
    @abstractmethod
    async def sign_up(self, email: str, password: str, 
                      user_data: Dict[str, Any]) -> AuthResult:
        """Registra un nuevo usuario"""
        pass
    
    @abstractmethod
    async def reset_password(self, email: str) -> bool:
        """Envía email de recuperación de contraseña"""
        pass
    
    @abstractmethod
    async def update_password(self, new_password: str) -> AuthResult:
        """Actualiza la contraseña del usuario actual"""
        pass
    
    @abstractmethod
    async def get_session(self) -> SessionInfo:
        """Obtiene información de la sesión actual"""
        pass
    
    @abstractmethod
    async def refresh_session(self) -> AuthResult:
        """Refresca el token de sesión"""
        pass
    
    @abstractmethod
    async def validate_token(self, token: str) -> bool:
        """Valida un token JWT"""
        pass
    
    @abstractmethod
    def is_authenticated(self) -> bool:
        """Verifica si hay una sesión activa"""
        pass
    
    @abstractmethod
    def get_current_user_id(self) -> Optional[str]:
        """Obtiene el ID del usuario actual"""
        pass
    
    @abstractmethod
    def get_access_token(self) -> Optional[str]:
        """Obtiene el token de acceso actual"""
        pass
    
    @abstractmethod
    async def delete_user(self, user_id: str) -> bool:
        """Elimina un usuario de Supabase Auth"""
        pass
