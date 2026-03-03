"""
Entidad Paciente - Representa un paciente del sistema
"""

from dataclasses import dataclass, field
from datetime import datetime, date
from typing import Optional, List
from uuid import UUID, uuid4
import re

from ...core.constants import AppConstants
from ...shared.exceptions.domain_exceptions import ValidationException


@dataclass
class Patient:
    """
    Entidad Paciente del sistema.
    Contiene toda la información demográfica y de contacto del paciente.
    """
    
    # Identificación
    id: UUID = field(default_factory=uuid4)
    document_type: str = "DNI"
    document_number: str = ""
    
    # Información personal
    first_name: str = ""
    last_name: str = ""
    birth_date: Optional[date] = None
    gender: str = "No especificado"
    marital_status: Optional[str] = None
    blood_type: Optional[str] = None
    
    # Contacto
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None
    
    # Información médica básica
    allergies: Optional[str] = None
    chronic_conditions: Optional[str] = None
    current_medications: Optional[str] = None
    
    # Metadata
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    created_by: Optional[UUID] = None
    
    def __post_init__(self):
        """Validaciones post-inicialización"""
        self.validate()
    
    def validate(self) -> None:
        """Valida la entidad completa"""
        errors = []
        
        # Validar tipo de documento
        if self.document_type not in AppConstants.DOCUMENT_TYPES:
            errors.append(f"Tipo de documento '{self.document_type}' no válido")
        
        # Validar número de documento
        if not self.document_number or len(self.document_number.strip()) < 3:
            errors.append("El número de documento es obligatorio")
        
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
        
        # Validar género
        if self.gender not in AppConstants.GENDERS:
            errors.append(f"Género '{self.gender}' no válido")
        
        # Validar email si se proporciona
        if self.email and not self._is_valid_email(self.email):
            errors.append("El correo electrónico no es válido")
        
        # Validar teléfono si se proporciona
        if self.phone and not self._is_valid_phone(self.phone):
            errors.append("El número de teléfono no es válido")
        
        # Validar fecha de nacimiento
        if self.birth_date and self.birth_date > date.today():
            errors.append("La fecha de nacimiento no puede ser futura")
        
        # Validar estado civil
        if self.marital_status and self.marital_status not in AppConstants.MARITAL_STATUSES:
            errors.append(f"Estado civil '{self.marital_status}' no válido")
        
        # Validar grupo sanguíneo
        if self.blood_type and self.blood_type not in AppConstants.BLOOD_TYPES:
            errors.append(f"Grupo sanguíneo '{self.blood_type}' no válido")
        
        if errors:
            raise ValidationException("Validación de paciente fallida", errors)
    
    @staticmethod
    def _is_valid_email(email: str) -> bool:
        """Valida formato de email"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def _is_valid_phone(phone: str) -> bool:
        """Valida formato de teléfono"""
        # Permite dígitos, espacios, guiones, paréntesis y +
        cleaned = re.sub(r'[\s\-\(\)\+]', '', phone)
        return cleaned.isdigit() and len(cleaned) >= 7
    
    @property
    def full_name(self) -> str:
        """Retorna nombre completo"""
        return f"{self.first_name} {self.last_name}".strip()
    
    @property
    def full_document(self) -> str:
        """Retorna documento completo"""
        return f"{self.document_type}: {self.document_number}"
    
    @property
    def initials(self) -> str:
        """Retorna iniciales del paciente"""
        initials = ""
        if self.first_name:
            initials += self.first_name[0].upper()
        if self.last_name:
            initials += self.last_name[0].upper()
        return initials or "P"
    
    @property
    def age(self) -> Optional[int]:
        """Calcula la edad del paciente"""
        if not self.birth_date:
            return None
        today = date.today()
        age = today.year - self.birth_date.year
        if today.month < self.birth_date.month or \
           (today.month == self.birth_date.month and today.day < self.birth_date.day):
            age -= 1
        return age
    
    @property
    def age_display(self) -> str:
        """Retorna edad formateada"""
        age = self.age
        if age is None:
            return "No especificado"
        return f"{age} años"
    
    def update(self, **kwargs) -> None:
        """Actualiza campos del paciente"""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        self.updated_at = datetime.now()
        self.validate()
    
    def to_dict(self) -> dict:
        """Convierte la entidad a diccionario"""
        return {
            'id': str(self.id),
            'document_type': self.document_type,
            'document_number': self.document_number,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'full_name': self.full_name,
            'birth_date': self.birth_date.isoformat() if self.birth_date else None,
            'age': self.age,
            'gender': self.gender,
            'marital_status': self.marital_status,
            'blood_type': self.blood_type,
            'phone': self.phone,
            'email': self.email,
            'address': self.address,
            'city': self.city,
            'emergency_contact_name': self.emergency_contact_name,
            'emergency_contact_phone': self.emergency_contact_phone,
            'allergies': self.allergies,
            'chronic_conditions': self.chronic_conditions,
            'current_medications': self.current_medications,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'created_by': str(self.created_by) if self.created_by else None,
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Patient':
        """Crea una entidad desde un diccionario"""
        birth_date = None
        if data.get('birth_date'):
            try:
                birth_date = date.fromisoformat(data['birth_date'])
            except (ValueError, TypeError):
                pass
        
        return cls(
            id=UUID(data['id']) if 'id' in data and data['id'] else uuid4(),
            document_type=data.get('document_type', 'DNI'),
            document_number=data.get('document_number', ''),
            first_name=data.get('first_name', ''),
            last_name=data.get('last_name', ''),
            birth_date=birth_date,
            gender=data.get('gender', 'No especificado'),
            marital_status=data.get('marital_status'),
            blood_type=data.get('blood_type'),
            phone=data.get('phone'),
            email=data.get('email'),
            address=data.get('address'),
            city=data.get('city'),
            emergency_contact_name=data.get('emergency_contact_name'),
            emergency_contact_phone=data.get('emergency_contact_phone'),
            allergies=data.get('allergies'),
            chronic_conditions=data.get('chronic_conditions'),
            current_medications=data.get('current_medications'),
            is_active=data.get('is_active', True),
            created_by=UUID(data['created_by']) if data.get('created_by') else None,
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else None,
            updated_at=datetime.fromisoformat(data['updated_at']) if data.get('updated_at') else None,
        )
    
    @classmethod
    def create(cls, document_type: str, document_number: str,
               first_name: str, last_name: str,
               birth_date: Optional[date] = None,
               gender: str = "No especificado",
               **kwargs) -> 'Patient':
        """
        Factory method para crear un nuevo paciente
        
        Args:
            document_type: Tipo de documento
            document_number: Número de documento
            first_name: Nombre
            last_name: Apellido
            birth_date: Fecha de nacimiento
            gender: Género
            **kwargs: Campos adicionales
            
        Returns:
            Nueva instancia de Patient
        """
        now = datetime.now()
        return cls(
            document_type=document_type,
            document_number=document_number.strip().upper(),
            first_name=first_name.strip(),
            last_name=last_name.strip(),
            birth_date=birth_date,
            gender=gender,
            created_at=now,
            updated_at=now,
            is_active=True,
            **kwargs
        )
