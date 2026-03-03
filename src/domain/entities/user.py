"""
Entidad Usuario - Representa un usuario del sistema
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List
from uuid import UUID, uuid4
import re

from ...core.constants import UserRole, AppConstants
from ...shared.exceptions.domain_exceptions import ValidationException


@dataclass
class User:
    """
    Entidad Usuario del sistema.
    Representa a cualquier usuario: administrador, médico o recepcionista.
    """
    
    # Identificación
    id: UUID = field(default_factory=uuid4)
    email: str = ""
    
    # Información personal
    first_name: str = ""
    last_name: str = ""
    phone: Optional[str] = None
    
    # Seguridad
    hashed_password: Optional[str] = None
    role: str = UserRole.RECEPCIONISTA.value
    is_active: bool = True
    
    # Metadata
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    last_login: Optional[datetime] = None
    
    # Campos de Supabase Auth
    supabase_uid: Optional[str] = None
    
    def __post_init__(self):
        """Validaciones post-inicialización"""
        self.validate()
    
    def validate(self) -> None:
        """Valida la entidad completa"""
        errors = []
        
        # Validar email
        if not self.email:
            errors.append("El correo electrónico es obligatorio")
        elif not self._is_valid_email(self.email):
            errors.append("El correo electrónico no es válido")
        elif len(self.email) > AppConstants.MAX_EMAIL_LENGTH:
            errors.append(f"El correo no puede exceder {AppConstants.MAX_EMAIL_LENGTH} caracteres")
        
        # Validar nombre
        if not self.first_name or len(self.first_name.strip()) < AppConstants.MIN_NAME_LENGTH:
            errors.append(f"El nombre debe tener al menos {AppConstants.MIN_NAME_LENGTH} caracteres")
        if len(self.first_name) > AppConstants.MAX_NAME_LENGTH:
            errors.append(f"El nombre no puede exceder {AppConstants.MAX_NAME_LENGTH} caracteres")
        
        # Validar apellido
        if not self.last_name or len(self.last_name.strip()) < AppConstants.MIN_NAME_LENGTH:
            errors.append(f"El apellido debe tener al menos {AppConstants.MIN_NAME_LENGTH} caracteres")
        if len(self.last_name) > AppConstants.MAX_NAME_LENGTH:
            errors.append(f"El apellido no puede exceder {AppConstants.MAX_NAME_LENGTH} caracteres")
        
        # Validar rol
        if self.role not in UserRole.get_all_roles():
            errors.append(f"Rol '{self.role}' no válido")
        
        if errors:
            raise ValidationException("Validación de usuario fallida", errors)
    
    @staticmethod
    def _is_valid_email(email: str) -> bool:
        """Valida formato de email"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @property
    def full_name(self) -> str:
        """Retorna nombre completo"""
        return f"{self.first_name} {self.last_name}".strip()
    
    @property
    def role_display(self) -> str:
        """Retorna nombre legible del rol"""
        return UserRole.get_display_name(self.role)
    
    @property
    def initials(self) -> str:
        """Retorna iniciales del usuario"""
        initials = ""
        if self.first_name:
            initials += self.first_name[0].upper()
        if self.last_name:
            initials += self.last_name[0].upper()
        return initials or "U"
    
    def has_permission(self, permission: str) -> bool:
        """Verifica si el usuario tiene un permiso específico"""
        from ...core.constants import AppConstants
        user_permissions = AppConstants.ROLE_PERMISSIONS.get(self.role, [])
        return permission in user_permissions
    
    def has_permissions(self, permissions: List[str]) -> bool:
        """Verifica si el usuario tiene todos los permisos especificados"""
        return all(self.has_permission(p) for p in permissions)
    
    def can_access_module(self, module: str) -> bool:
        """Verifica si puede acceder a un módulo"""
        module_permissions = {
            'users': ['users:read'],
            'patients': ['patients:read'],
            'histories': ['histories:read'],
            'settings': ['settings:read'],
        }
        required = module_permissions.get(module, [])
        return any(self.has_permission(p) for p in required)
    
    def update_last_login(self) -> None:
        """Actualiza fecha de último login"""
        self.last_login = datetime.now()
    
    def deactivate(self) -> None:
        """Desactiva el usuario"""
        self.is_active = False
        self.updated_at = datetime.now()
    
    def activate(self) -> None:
        """Activa el usuario"""
        self.is_active = True
        self.updated_at = datetime.now()
    
    def to_dict(self) -> dict:
        """Convierte la entidad a diccionario"""
        return {
            'id': str(self.id),
            'email': self.email,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'phone': self.phone,
            'role': self.role,
            'is_active': self.is_active,
            'full_name': self.full_name,
            'initials': self.initials,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'last_login': self.last_login.isoformat() if self.last_login else None,
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'User':
        """Crea una entidad desde un diccionario"""
        return cls(
            id=UUID(data['id']) if 'id' in data and data['id'] else uuid4(),
            email=data.get('email', ''),
            first_name=data.get('first_name', ''),
            last_name=data.get('last_name', ''),
            phone=data.get('phone'),
            hashed_password=data.get('hashed_password'),
            role=data.get('role', UserRole.RECEPCIONISTA.value),
            is_active=data.get('is_active', True),
            supabase_uid=data.get('supabase_uid'),
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else None,
            updated_at=datetime.fromisoformat(data['updated_at']) if data.get('updated_at') else None,
            last_login=datetime.fromisoformat(data['last_login']) if data.get('last_login') else None,
        )
    
    @classmethod
    def create(cls, email: str, first_name: str, last_name: str, 
               role: str = UserRole.RECEPCIONISTA.value,
               phone: Optional[str] = None) -> 'User':
        """
        Factory method para crear un nuevo usuario
        
        Args:
            email: Correo electrónico
            first_name: Nombre
            last_name: Apellido
            role: Rol del usuario
            phone: Teléfono opcional
            
        Returns:
            Nueva instancia de User
        """
        now = datetime.now()
        return cls(
            email=email.lower().strip(),
            first_name=first_name.strip(),
            last_name=last_name.strip(),
            role=role,
            phone=phone,
            created_at=now,
            updated_at=now,
            is_active=True
        )
