"""
Validador de formularios completos
"""

from typing import Dict, List, Callable, Any, Optional
from dataclasses import dataclass, field

from .field_validator import ValidationResult


@dataclass
class FormValidationResult:
    """Resultado de validación de formulario"""
    is_valid: bool
    errors: Dict[str, str] = field(default_factory=dict)
    
    def add_error(self, field: str, message: str) -> None:
        """Agrega un error al resultado"""
        self.errors[field] = message
        self.is_valid = False
    
    def get_error(self, field: str) -> str:
        """Obtiene el error de un campo"""
        return self.errors.get(field, "")
    
    def has_error(self, field: str) -> bool:
        """Verifica si un campo tiene error"""
        return field in self.errors
    
    def merge(self, other: 'FormValidationResult') -> 'FormValidationResult':
        """Combina dos resultados de validación"""
        merged_errors = {**self.errors, **other.errors}
        return FormValidationResult(
            is_valid=self.is_valid and other.is_valid,
            errors=merged_errors
        )


class FormValidator:
    """Validador de formularios"""
    
    def __init__(self):
        self._rules: Dict[str, List[Callable[[Any], ValidationResult]]] = {}
        self._conditional_rules: List[tuple] = []
    
    def add_rule(self, field: str, 
                 validator: Callable[[Any], ValidationResult]) -> 'FormValidator':
        """Agrega una regla de validación a un campo"""
        if field not in self._rules:
            self._rules[field] = []
        self._rules[field].append(validator)
        return self
    
    def add_conditional_rule(self, condition: Callable[[Dict], bool],
                            field: str,
                            validator: Callable[[Any], ValidationResult]) -> 'FormValidator':
        """Agrega una regla condicional"""
        self._conditional_rules.append((condition, field, validator))
        return self
    
    def validate(self, data: Dict[str, Any]) -> FormValidationResult:
        """Valida todos los campos del formulario"""
        result = FormValidationResult(is_valid=True)
        
        # Validar reglas normales
        for field, validators in self._rules.items():
            value = data.get(field)
            for validator in validators:
                validation = validator(value)
                if not validation.is_valid:
                    result.add_error(field, validation.error_message)
                    break  # Solo mostrar primer error por campo
        
        # Validar reglas condicionales
        for condition, field, validator in self._conditional_rules:
            if condition(data):
                value = data.get(field)
                validation = validator(value)
                if not validation.is_valid:
                    result.add_error(field, validation.error_message)
        
        return result
    
    @staticmethod
    def validate_required_fields(data: Dict[str, Any], 
                                  required_fields: List[str]) -> FormValidationResult:
        """Valida campos obligatorios"""
        result = FormValidationResult(is_valid=True)
        
        for field in required_fields:
            value = data.get(field)
            if value is None or (isinstance(value, str) and not value.strip()):
                result.add_error(field, "Este campo es obligatorio")
        
        return result
    
    @staticmethod
    def create_simple_validator(required_fields: List[str] = None,
                                 email_fields: List[str] = None,
                                 min_lengths: Dict[str, int] = None) -> 'FormValidator':
        """Crea un validador simple con reglas comunes"""
        from .field_validator import FieldValidator
        
        validator = FormValidator()
        
        if required_fields:
            for field in required_fields:
                validator.add_rule(field, FieldValidator.required)
        
        if email_fields:
            for field in email_fields:
                validator.add_rule(field, FieldValidator.email)
        
        if min_lengths:
            for field, min_len in min_lengths.items():
                validator.add_rule(
                    field, 
                    lambda v, ml=min_len: FieldValidator.min_length(v, ml)
                )
        
        return validator
