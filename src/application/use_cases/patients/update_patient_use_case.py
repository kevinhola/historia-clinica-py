"""
Caso de uso: Actualizar Paciente
"""

from dataclasses import dataclass
from typing import Optional
from datetime import date
from uuid import UUID

from ....domain.interfaces.patient_repository import IPatientRepository
from ....core.dependency_container import get_container
from ....core.constants import Messages
from ...dto.patient_dto import PatientUpdateDTO, PatientResponseDTO
from ....shared.exceptions.domain_exceptions import EntityNotFoundException


@dataclass
class UpdatePatientRequest:
    """Request del caso de uso"""
    patient_id: UUID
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
class UpdatePatientResponse:
    """Response del caso de uso"""
    success: bool
    patient: Optional[PatientResponseDTO] = None
    error_message: Optional[str] = None


class UpdatePatientUseCase:
    """
    Caso de uso para actualizar un paciente.
    """
    
    def __init__(self, patient_repository: Optional[IPatientRepository] = None):
        container = get_container()
        self._patient_repository = patient_repository or container.resolve(IPatientRepository)
    
    async def execute(self, request: UpdatePatientRequest) -> UpdatePatientResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: Datos de actualización
            
        Returns:
            Resultado de la operación
        """
        try:
            # 1. Buscar paciente
            patient = await self._patient_repository.get_by_id(request.patient_id)
            if not patient:
                raise EntityNotFoundException("Paciente", str(request.patient_id))
            
            # 2. Actualizar campos
            if request.first_name is not None:
                patient.first_name = request.first_name
            if request.last_name is not None:
                patient.last_name = request.last_name
            if request.birth_date is not None:
                patient.birth_date = request.birth_date
            if request.gender is not None:
                patient.gender = request.gender
            if request.marital_status is not None:
                patient.marital_status = request.marital_status
            if request.blood_type is not None:
                patient.blood_type = request.blood_type
            if request.phone is not None:
                patient.phone = request.phone
            if request.email is not None:
                patient.email = request.email
            if request.address is not None:
                patient.address = request.address
            if request.city is not None:
                patient.city = request.city
            if request.emergency_contact_name is not None:
                patient.emergency_contact_name = request.emergency_contact_name
            if request.emergency_contact_phone is not None:
                patient.emergency_contact_phone = request.emergency_contact_phone
            if request.allergies is not None:
                patient.allergies = request.allergies
            if request.chronic_conditions is not None:
                patient.chronic_conditions = request.chronic_conditions
            if request.current_medications is not None:
                patient.current_medications = request.current_medications
            if request.is_active is not None:
                patient.is_active = request.is_active
            
            patient.updated_at = __import__('datetime').datetime.now()
            
            # 3. Validar y guardar
            patient.validate()
            updated_patient = await self._patient_repository.update(patient)
            
            # 4. Retornar respuesta
            return UpdatePatientResponse(
                success=True,
                patient=PatientResponseDTO.from_entity(updated_patient)
            )
            
        except EntityNotFoundException as e:
            return UpdatePatientResponse(
                success=False,
                error_message=str(e)
            )
        except Exception as e:
            return UpdatePatientResponse(
                success=False,
                error_message=Messages.ERROR_GENERIC
            )
