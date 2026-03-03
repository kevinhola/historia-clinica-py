"""
Excepciones del dominio
"""

from typing import List, Optional


class DomainException(Exception):
    """Excepción base del dominio"""
    
    def __init__(self, message: str, errors: Optional[List[str]] = None):
        super().__init__(message)
        self.message = message
        self.errors = errors or []
    
    def __str__(self) -> str:
        if self.errors:
            return f"{self.message}: {', '.join(self.errors)}"
        return self.message


class ValidationException(DomainException):
    """Excepción de validación de entidades"""
    pass


class EntityNotFoundException(DomainException):
    """Excepción cuando no se encuentra una entidad"""
    
    def __init__(self, entity_name: str, identifier: str):
        super().__init__(f"{entity_name} no encontrado: {identifier}")
        self.entity_name = entity_name
        self.identifier = identifier


class DuplicateEntityException(DomainException):
    """Excepción cuando ya existe una entidad"""
    
    def __init__(self, entity_name: str, field: str, value: str):
        super().__init__(f"Ya existe un {entity_name} con {field}: {value}")
        self.entity_name = entity_name
        self.field = field
        self.value = value


class BusinessRuleException(DomainException):
    """Excepción cuando se viola una regla de negocio"""
    pass
