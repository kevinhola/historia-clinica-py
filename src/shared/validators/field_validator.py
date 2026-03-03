"""
Validador de campos individuales
"""

import re
from typing import Optional, List, Callable, Any
from datetime import date

from ...core.constants import AppConstants, Messages


class ValidationResult:
    """Resultado de validación de un campo"""
    
    def __init__(self, is_valid: bool, error_message: str = ""):
        self.is_valid = is_valid
        self.error_message = error_message
    
    @classmethod
    def valid(cls) -> 'ValidationResult':
        return cls(True)
    
    @classmethod
    def invalid(cls, message: str) -> 'ValidationResult':
        return cls(False, message)


class FieldValidator:
    """Validador de campos individuales"""
    
    @staticmethod
    def required(value: Any, field_name: str = "Este campo") -> ValidationResult:
        """Valida que el campo no esté vacío"""
        if value is None:
            return ValidationResult.invalid(Messages.VALIDATION_REQUIRED)
        if isinstance(value, str) and not value.strip():
            return ValidationResult.invalid(Messages.VALIDATION_REQUIRED)
        if isinstance(value, (list, dict)) and len(value) == 0:
            return ValidationResult.invalid(Messages.VALIDATION_REQUIRED)
        return ValidationResult.valid()
    
    @staticmethod
    def min_length(value: str, min_len: int, 
                   field_name: str = "Este campo") -> ValidationResult:
        """Valida longitud mínima"""
        if value and len(value.strip()) < min_len:
            return ValidationResult.invalid(
                Messages.VALIDATION_MIN_LENGTH.format(min=min_len)
            )
        return ValidationResult.valid()
    
    @staticmethod
    def max_length(value: str, max_len: int,
                   field_name: str = "Este campo") -> ValidationResult:
        """Valida longitud máxima"""
        if value and len(value) > max_len:
            return ValidationResult.invalid(
                Messages.VALIDATION_MAX_LENGTH.format(max=max_len)
            )
        return ValidationResult.valid()
    
    @staticmethod
    def email(value: str) -> ValidationResult:
        """Valida formato de email"""
        if not value:
            return ValidationResult.valid()
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, value):
            return ValidationResult.invalid(Messages.VALIDATION_EMAIL)
        return ValidationResult.valid()
    
    @staticmethod
    def phone(value: str) -> ValidationResult:
        """Valida formato de teléfono"""
        if not value:
            return ValidationResult.valid()
        cleaned = re.sub(r'[\s\-\(\)\+]', '', value)
        if not cleaned.isdigit() or len(cleaned) < 7:
            return ValidationResult.invalid("Teléfono inválido")
        return ValidationResult.valid()
    
    @staticmethod
    def dni(value: str) -> ValidationResult:
        """Valida formato de DNI argentino"""
        if not value:
            return ValidationResult.valid()
        cleaned = re.sub(r'\.', '', value)
        if not cleaned.isdigit() or not 7 <= len(cleaned) <= 8:
            return ValidationResult.invalid("DNI inválido")
        return ValidationResult.valid()
    
    @staticmethod
    def date_not_future(value: date) -> ValidationResult:
        """Valida que la fecha no sea futura"""
        if value and value > date.today():
            return ValidationResult.invalid(Messages.VALIDATION_INVALID_DATE)
        return ValidationResult.valid()
    
    @staticmethod
    def date_range(start: date, end: date) -> ValidationResult:
        """Valida rango de fechas"""
        if start and end and start > end:
            return ValidationResult.invalid("La fecha inicial no puede ser posterior a la final")
        return ValidationResult.valid()
    
    @staticmethod
    def numeric_range(value: Optional[float], min_val: float, 
                      max_val: float, field_name: str = "Valor") -> ValidationResult:
        """Valida rango numérico"""
        if value is None:
            return ValidationResult.valid()
        if value < min_val or value > max_val:
            return ValidationResult.invalid(
                f"{field_name} debe estar entre {min_val} y {max_val}"
            )
        return ValidationResult.valid()
    
    @staticmethod
    def integer_range(value: Optional[int], min_val: int,
                      max_val: int, field_name: str = "Valor") -> ValidationResult:
        """Valida rango entero"""
        if value is None:
            return ValidationResult.valid()
        if value < min_val or value > max_val:
            return ValidationResult.invalid(
                f"{field_name} debe estar entre {min_val} y {max_val}"
            )
        return ValidationResult.valid()
    
    @staticmethod
    def blood_pressure(value: str) -> ValidationResult:
        """Valida formato de presión arterial (ej: 120/80)"""
        if not value:
            return ValidationResult.valid()
        pattern = r'^\d{2,3}/\d{2,3}$'
        if not re.match(pattern, value):
            return ValidationResult.invalid("Formato inválido. Use: 120/80")
        return ValidationResult.valid()
    
    @staticmethod
    def password_strength(password: str) -> ValidationResult:
        """Valida fortaleza de contraseña"""
        if len(password) < AppConstants.MIN_PASSWORD_LENGTH:
            return ValidationResult.invalid(
                f"La contraseña debe tener al menos {AppConstants.MIN_PASSWORD_LENGTH} caracteres"
            )
        if not re.search(r'[A-Z]', password):
            return ValidationResult.invalid("Debe contener al menos una mayúscula")
        if not re.search(r'[a-z]', password):
            return ValidationResult.invalid("Debe contener al menos una minúscula")
        if not re.search(r'\d', password):
            return ValidationResult.invalid("Debe contener al menos un número")
        return ValidationResult.valid()
    
    @staticmethod
    def match(value1: str, value2: str, 
              field_name: str = "Los campos") -> ValidationResult:
        """Valida que dos campos coincidan"""
        if value1 != value2:
            return ValidationResult.invalid(Messages.VALIDATION_PASSWORD_MATCH)
        return ValidationResult.valid()
    
    @staticmethod
    def custom(value: Any, validator: Callable[[Any], bool], 
               error_message: str) -> ValidationResult:
        """Validación personalizada"""
        if not validator(value):
            return ValidationResult.invalid(error_message)
        return ValidationResult.valid()
