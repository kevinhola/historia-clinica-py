"""
DTOs para Autenticación
"""

from dataclasses import dataclass
from typing import Optional, Dict, Any


@dataclass
class LoginDTO:
    """DTO para login"""
    email: str
    password: str
    remember_me: bool = False
    
    def validate(self) -> list:
        """Valida el DTO"""
        errors = []
        if not self.email or '@' not in self.email:
            errors.append("Email inválido")
        if not self.password:
            errors.append("Contraseña es obligatoria")
        return errors


@dataclass
class AuthResponseDTO:
    """DTO de respuesta de autenticación"""
    success: bool
    user_id: Optional[str] = None
    email: Optional[str] = None
    access_token: Optional[str] = None
    refresh_token: Optional[str] = None
    expires_at: Optional[str] = None
    role: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    full_name: Optional[str] = None
    error_message: Optional[str] = None
    
    @property
    def is_authenticated(self) -> bool:
        """Verifica si está autenticado"""
        return self.success and self.access_token is not None


@dataclass
class SessionDTO:
    """DTO para información de sesión"""
    is_valid: bool
    user_id: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None
    expires_at: Optional[str] = None
    
    @property
    def is_expired(self) -> bool:
        """Verifica si la sesión expiró"""
        if not self.expires_at:
            return True
        from datetime import datetime
        try:
            expires = datetime.fromisoformat(self.expires_at)
            return datetime.now() > expires
        except:
            return True
