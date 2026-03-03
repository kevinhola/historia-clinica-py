"""
Caso de uso: Obtener Paciente
"""

from dataclasses import dataclass
from typing import Optional
from uuid import UUID

from ....domain.interfaces.patient_repository import IPatientRepository
from ....core.dependency_container import get_container
from ...dto.patient_dto import PatientResponseDTO
from ....shared.exceptions.domain_exceptions import EntityNotFoundException


@dataclass
class GetPatientRequest:
    """Request del caso de uso"""
    patient_id: UUID


@dataclass
class GetPatientResponse:
    """Response del caso de uso"""
    success: bool
    patient: Optional[PatientResponseDTO] = None
    error_message: Optional[str] = None


class GetPatientUseCase:
    """
    Caso de uso para obtener un paciente por su ID.
    """
    
    def __init__(self, patient_repository: Optional[IPatientRepository] = None):
        container = get_container()
        self._patient_repository = patient_repository or container.resolve(IPatientRepository)
    
    async def execute(self, request: GetPatientRequest) -> GetPatientResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: ID del paciente
            
        Returns:
            Datos del paciente
        """
        try:
            patient = await self._patient_repository.get_by_id(request.patient_id)
            
            if not patient:
                raise EntityNotFoundException("Paciente", str(request.patient_id))
            
            return GetPatientResponse(
                success=True,
                patient=PatientResponseDTO.from_entity(patient)
            )
            
        except EntityNotFoundException as e:
            return GetPatientResponse(
                success=False,
                error_message=str(e)
            )
        except Exception as e:
            return GetPatientResponse(
                success=False,
                error_message="Error al obtener el paciente"
            )
