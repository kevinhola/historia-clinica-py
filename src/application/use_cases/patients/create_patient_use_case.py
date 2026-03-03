"""
Caso de uso: Crear Paciente
"""

from dataclasses import dataclass
from typing import Optional
from datetime import date
from uuid import UUID

from ....domain.interfaces.patient_repository import IPatientRepository
from ....domain.entities.patient import Patient
from ....core.dependency_container import get_container
from ....core.constants import Messages
from ...dto.patient_dto import PatientCreateDTO, PatientResponseDTO
from ....shared.exceptions.domain_exceptions import DuplicateEntityException


@dataclass
class CreatePatientRequest:
    """Request del caso de uso"""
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
    created_by: Optional[UUID] = None


@dataclass
class CreatePatientResponse:
    """Response del caso de uso"""
    success: bool
    patient: Optional[PatientResponseDTO] = None
    error_message: Optional[str] = None


class CreatePatientUseCase:
    """
    Caso de uso para crear un nuevo paciente.
    """
    
    def __init__(self, patient_repository: Optional[IPatientRepository] = None):
        container = get_container()
        self._patient_repository = patient_repository or container.resolve(IPatientRepository)
    
    async def execute(self, request: CreatePatientRequest) -> CreatePatientResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: Datos del paciente a crear
            
        Returns:
            Resultado de la operación
        """
        try:
            # 1. Validar DTO
            dto = PatientCreateDTO(
                document_type=request.document_type,
                document_number=request.document_number.strip().upper(),
                first_name=request.first_name.strip(),
                last_name=request.last_name.strip(),
                birth_date=request.birth_date,
                gender=request.gender,
                marital_status=request.marital_status,
                blood_type=request.blood_type,
                phone=request.phone,
                email=request.email.lower().strip() if request.email else None,
                address=request.address,
                city=request.city,
                emergency_contact_name=request.emergency_contact_name,
                emergency_contact_phone=request.emergency_contact_phone,
                allergies=request.allergies,
                chronic_conditions=request.chronic_conditions,
                current_medications=request.current_medications
            )
            
            validation_errors = dto.validate()
            if validation_errors:
                return CreatePatientResponse(
                    success=False,
                    error_message="; ".join(validation_errors)
                )
            
            # 2. Verificar que no exista el documento
            exists = await self._patient_repository.exists_by_document(
                dto.document_type,
                dto.document_number
            )
            if exists:
                raise DuplicateEntityException(
                    "Paciente", 
                    "documento", 
                    f"{dto.document_type} {dto.document_number}"
                )
            
            # 3. Crear paciente
            patient = Patient.create(
                document_type=dto.document_type,
                document_number=dto.document_number,
                first_name=dto.first_name,
                last_name=dto.last_name,
                birth_date=dto.birth_date,
                gender=dto.gender,
                marital_status=dto.marital_status,
                blood_type=dto.blood_type,
                phone=dto.phone,
                email=dto.email,
                address=dto.address,
                city=dto.city,
                emergency_contact_name=dto.emergency_contact_name,
                emergency_contact_phone=dto.emergency_contact_phone,
                allergies=dto.allergies,
                chronic_conditions=dto.chronic_conditions,
                current_medications=dto.current_medications
            )
            patient.created_by = request.created_by
            
            created_patient = await self._patient_repository.create(patient)
            
            # 4. Retornar respuesta
            return CreatePatientResponse(
                success=True,
                patient=PatientResponseDTO.from_entity(created_patient)
            )
            
        except DuplicateEntityException as e:
            return CreatePatientResponse(
                success=False,
                error_message=str(e)
            )
        except Exception as e:
            return CreatePatientResponse(
                success=False,
                error_message=Messages.ERROR_GENERIC
            )
