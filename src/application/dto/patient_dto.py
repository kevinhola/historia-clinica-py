"""
DTOs para Pacientes
"""

from dataclasses import dataclass
from typing import Optional
from datetime import date
from uuid import UUID


@dataclass
class PatientCreateDTO:
    """DTO para crear un paciente"""
    document_type: str = "DNI"
    document_number: str = ""
    first_name: str = ""
    last_name: str = ""
    birth_date: Optional[date] = None
    gender: str = "No especificado"
    marital_status: Optional[str] = None
    blood_type: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None
    allergies: Optional[str] = None
    chronic_conditions: Optional[str] = None
    current_medications: Optional[str] = None
    
    def validate(self) -> list:
        """Valida el DTO"""
        errors = []
        if not self.document_number or len(self.document_number) < 3:
            errors.append("Número de documento es obligatorio")
        if not self.first_name or len(self.first_name) < 2:
            errors.append("Nombre debe tener al menos 2 caracteres")
        if not self.last_name or len(self.last_name) < 2:
            errors.append("Apellido debe tener al menos 2 caracteres")
        return errors


@dataclass
class PatientUpdateDTO:
    """DTO para actualizar un paciente"""
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    birth_date: Optional[date] = None
    gender: Optional[str] = None
    marital_status: Optional[str] = None
    blood_type: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None
    allergies: Optional[str] = None
    chronic_conditions: Optional[str] = None
    current_medications: Optional[str] = None
    is_active: Optional[bool] = None


@dataclass
class PatientResponseDTO:
    """DTO de respuesta para pacientes"""
    id: str
    document_type: str
    document_number: str
    full_document: str
    first_name: str
    last_name: str
    full_name: str
    birth_date: Optional[str]
    age: Optional[int]
    age_display: str
    gender: str
    marital_status: Optional[str]
    blood_type: Optional[str]
    phone: Optional[str]
    email: Optional[str]
    address: Optional[str]
    city: Optional[str]
    emergency_contact_name: Optional[str]
    emergency_contact_phone: Optional[str]
    allergies: Optional[str]
    chronic_conditions: Optional[str]
    current_medications: Optional[str]
    is_active: bool
    initials: str
    created_at: Optional[str]
    
    @classmethod
    def from_entity(cls, patient) -> 'PatientResponseDTO':
        """Crea DTO desde entidad"""
        return cls(
            id=str(patient.id),
            document_type=patient.document_type,
            document_number=patient.document_number,
            full_document=patient.full_document,
            first_name=patient.first_name,
            last_name=patient.last_name,
            full_name=patient.full_name,
            birth_date=patient.birth_date.isoformat() if patient.birth_date else None,
            age=patient.age,
            age_display=patient.age_display,
            gender=patient.gender,
            marital_status=patient.marital_status,
            blood_type=patient.blood_type,
            phone=patient.phone,
            email=patient.email,
            address=patient.address,
            city=patient.city,
            emergency_contact_name=patient.emergency_contact_name,
            emergency_contact_phone=patient.emergency_contact_phone,
            allergies=patient.allergies,
            chronic_conditions=patient.chronic_conditions,
            current_medications=patient.current_medications,
            is_active=patient.is_active,
            initials=patient.initials,
            created_at=patient.created_at.isoformat() if patient.created_at else None,
        )
