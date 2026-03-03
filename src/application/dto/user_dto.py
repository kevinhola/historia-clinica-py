"""
DTOs para Usuarios
"""

from dataclasses import dataclass
from typing import Optional
from uuid import UUID

from ...core.constants import UserRole


@dataclass
class UserCreateDTO:
    """DTO para crear un usuario"""
    email: str
    password: str
    first_name: str
    last_name: str
    role: str = UserRole.RECEPCIONISTA.value
    phone: Optional[str] = None
    
    def validate(self) -> list:
        """Valida el DTO"""
        errors = []
        if not self.email or '@' not in self.email:
            errors.append("Email inválido")
        if not self.password or len(self.password) < 8:
            errors.append("Contraseña debe tener al menos 8 caracteres")
        if not self.first_name or len(self.first_name) < 2:
            errors.append("Nombre debe tener al menos 2 caracteres")
        if not self.last_name or len(self.last_name) < 2:
            errors.append("Apellido debe tener al menos 2 caracteres")
        if self.role not in UserRole.get_all_roles():
            errors.append(f"Rol inválido: {self.role}")
        return errors


@dataclass
class UserUpdateDTO:
    """DTO para actualizar un usuario"""
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None
    
    def validate(self) -> list:
        """Valida el DTO"""
        errors = []
        if self.first_name is not None and len(self.first_name) < 2:
            errors.append("Nombre debe tener al menos 2 caracteres")
        if self.last_name is not None and len(self.last_name) < 2:
            errors.append("Apellido debe tener al menos 2 caracteres")
        if self.role is not None and self.role not in UserRole.get_all_roles():
            errors.append(f"Rol inválido: {self.role}")
        return errors


@dataclass
class UserResponseDTO:
    """DTO de respuesta para usuarios"""
    id: str
    email: str
    first_name: str
    last_name: str
    full_name: str
    role: str
    role_display: str
    phone: Optional[str]
    is_active: bool
    initials: str
    created_at: Optional[str]
    last_login: Optional[str]
    
    @classmethod
    def from_entity(cls, user) -> 'UserResponseDTO':
        """Crea DTO desde entidad"""
        return cls(
            id=str(user.id),
            email=user.email,
            first_name=user.first_name,
            last_name=user.last_name,
            full_name=user.full_name,
            role=user.role,
            role_display=user.role_display,
            phone=user.phone,
            is_active=user.is_active,
            initials=user.initials,
            created_at=user.created_at.isoformat() if user.created_at else None,
            last_login=user.last_login.isoformat() if user.last_login else None,
        )
