"""
Value Object Phone - Representa un número de teléfono válido
"""

import re
from dataclasses import dataclass
from typing import Optional

from ...shared.exceptions.domain_exceptions import ValidationException


@dataclass(frozen=True)
class Phone:
    """
    Value Object para números de teléfono.
    Normaliza y valida números de teléfono.
    """
    value: str
    country_code: Optional[str] = None
    
    def __post_init__(self):
        """Valida el teléfono al crear"""
        if not self._is_valid(self.value):
            raise ValidationException(f"Teléfono inválido: {self.value}")
    
    @staticmethod
    def _is_valid(phone: str) -> bool:
        """Valida formato de teléfono"""
        if not phone:
            return False
        # Elimina caracteres no numéricos excepto + al inicio
        cleaned = re.sub(r'[^\d+]', '', phone)
        if cleaned.startswith('+'):
            cleaned = cleaned[1:]
        # Debe tener entre 7 y 15 dígitos
        return 7 <= len(cleaned) <= 15 and cleaned.isdigit()
    
    @property
    def normalized(self) -> str:
        """Retorna el número normalizado (solo dígitos)"""
        return re.sub(r'\D', '', self.value)
    
    @property
    def formatted(self) -> str:
        """Retorna el número formateado"""
        digits = self.normalized
        if len(digits) == 10:  # Formato móvil argentino
            return f"{digits[:2]} {digits[2:6]}-{digits[6:]}"
        elif len(digits) == 8:  # Formato fijo
            return f"{digits[:4]}-{digits[4:]}"
        return self.value
    
    def __str__(self) -> str:
        return self.value
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, Phone):
            return False
        return self.normalized == other.normalized
    
    def __hash__(self) -> int:
        return hash(self.normalized)
    
    @classmethod
    def create(cls, phone: str, country_code: Optional[str] = None) -> Optional['Phone']:
        """
        Factory method que retorna None si el teléfono es inválido
        
        Args:
            phone: String del teléfono
            country_code: Código de país opcional
            
        Returns:
            Phone o None
        """
        try:
            return cls(phone.strip(), country_code)
        except ValidationException:
            return None
    
    @classmethod
    def from_international(cls, phone: str) -> Optional['Phone']:
        """
        Crea desde formato internacional (+XX...)
        
        Args:
            phone: Número en formato internacional
            
        Returns:
            Phone o None
        """
        if not phone.startswith('+'):
            return None
        
        match = re.match(r'\+(\d{1,3})(\d+)', phone)
        if match:
            country_code, number = match.groups()
            return cls.create(f"+{country_code} {number}", country_code)
        return None
