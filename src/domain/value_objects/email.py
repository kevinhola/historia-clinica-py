"""
Value Object Email - Representa un email válido
"""

import re
from dataclasses import dataclass
from typing import Optional

from ...shared.exceptions.domain_exceptions import ValidationException


@dataclass(frozen=True)
class Email:
    """
    Value Object para emails.
    Garantiza que el email siempre sea válido.
    """
    value: str
    
    def __post_init__(self):
        """Valida el email al crear"""
        if not self._is_valid(self.value):
            raise ValidationException(f"Email inválido: {self.value}")
    
    @staticmethod
    def _is_valid(email: str) -> bool:
        """Valida formato de email"""
        if not email:
            return False
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @property
    def domain(self) -> str:
        """Retorna el dominio del email"""
        return self.value.split('@')[1]
    
    @property
    def local_part(self) -> str:
        """Retorna la parte local del email"""
        return self.value.split('@')[0]
    
    def __str__(self) -> str:
        return self.value
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, Email):
            return False
        return self.value.lower() == other.value.lower()
    
    def __hash__(self) -> int:
        return hash(self.value.lower())
    
    @classmethod
    def create(cls, email: str) -> Optional['Email']:
        """
        Factory method que retorna None si el email es inválido
        
        Args:
            email: String del email
            
        Returns:
            Email o None
        """
        try:
            return cls(email.lower().strip())
        except ValidationException:
            return None
