"""
Value Object Document - Representa un documento de identidad válido
"""

import re
from dataclasses import dataclass
from typing import Optional

from ...core.constants import AppConstants
from ...shared.exceptions.domain_exceptions import ValidationException


@dataclass(frozen=True)
class Document:
    """
    Value Object para documentos de identidad.
    Valida según el tipo de documento.
    """
    document_type: str
    number: str
    
    def __post_init__(self):
        """Valida el documento al crear"""
        if self.document_type not in AppConstants.DOCUMENT_TYPES:
            raise ValidationException(f"Tipo de documento inválido: {self.document_type}")
        
        if not self._is_valid_number(self.number):
            raise ValidationException(f"Número de documento inválido: {self.number}")
    
    def _is_valid_number(self, number: str) -> bool:
        """Valida el número según el tipo de documento"""
        if not number or len(number.strip()) < 3:
            return False
        
        number = number.strip().upper()
        
        if self.document_type == "DNI":
            # DNI argentino: 7-8 dígitos
            return number.isdigit() and 7 <= len(number) <= 8
        
        elif self.document_type == "PASAPORTE":
            # Pasaporte: letras y números, 6-9 caracteres
            return re.match(r'^[A-Z0-9]{6,9}$', number) is not None
        
        elif self.document_type == "CEDULA":
            # Cédula: varios formatos, mínimo 5 caracteres
            return len(number) >= 5
        
        elif self.document_type == "OTRO":
            # Otro: cualquier formato, mínimo 3 caracteres
            return len(number) >= 3
        
        return False
    
    @property
    def normalized(self) -> str:
        """Retorna el número normalizado"""
        return self.number.strip().upper()
    
    @property
    def formatted(self) -> str:
        """Retorna el documento formateado"""
        if self.document_type == "DNI":
            # Formato: XX.XXX.XXX
            num = self.normalized
            if len(num) == 8:
                return f"{num[:2]}.{num[2:5]}.{num[5:]}"
            elif len(num) == 7:
                return f"{num[0]}.{num[1:4]}.{num[4:]}"
        return self.normalized
    
    @property
    def full_display(self) -> str:
        """Retorna el documento completo (tipo + número)"""
        return f"{self.document_type} {self.formatted}"
    
    def __str__(self) -> str:
        return self.full_display
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, Document):
            return False
        return (self.document_type == other.document_type and 
                self.normalized == other.normalized)
    
    def __hash__(self) -> int:
        return hash((self.document_type, self.normalized))
    
    @classmethod
    def create(cls, document_type: str, number: str) -> Optional['Document']:
        """
        Factory method que retorna None si el documento es inválido
        
        Args:
            document_type: Tipo de documento
            number: Número de documento
            
        Returns:
            Document o None
        """
        try:
            return cls(document_type, number)
        except ValidationException:
            return None
    
    @classmethod
    def create_dni(cls, number: str) -> Optional['Document']:
        """Factory method específico para DNI"""
        return cls.create("DNI", number)
    
    @classmethod
    def create_passport(cls, number: str) -> Optional['Document']:
        """Factory method específico para Pasaporte"""
        return cls.create("PASAPORTE", number)
