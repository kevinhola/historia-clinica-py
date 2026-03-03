"""
Caso de uso: Listar Pacientes
"""

from dataclasses import dataclass
from typing import List

from ....domain.interfaces.patient_repository import IPatientRepository
from ....core.dependency_container import get_container
from ...dto.patient_dto import PatientResponseDTO


@dataclass
class ListPatientsRequest:
    """Request del caso de uso"""
    skip: int = 0
    limit: int = 100
    only_active: bool = True


@dataclass
class ListPatientsResponse:
    """Response del caso de uso"""
    success: bool
    patients: List[PatientResponseDTO]
    total: int
    error_message: str = ""


class ListPatientsUseCase:
    """
    Caso de uso para listar pacientes con paginación.
    """
    
    def __init__(self, patient_repository: Optional[IPatientRepository] = None):
        container = get_container()
        self._patient_repository = patient_repository or container.resolve(IPatientRepository)
    
    async def execute(self, request: ListPatientsRequest) -> ListPatientsResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: Parámetros de paginación
            
        Returns:
            Lista de pacientes
        """
        try:
            patients = await self._patient_repository.get_all(
                skip=request.skip,
                limit=request.limit,
                only_active=request.only_active
            )
            
            patient_dtos = [PatientResponseDTO.from_entity(p) for p in patients]
            total = await self._patient_repository.count(only_active=request.only_active)
            
            return ListPatientsResponse(
                success=True,
                patients=patient_dtos,
                total=total
            )
            
        except Exception as e:
            return ListPatientsResponse(
                success=False,
                patients=[],
                total=0,
                error_message="Error al cargar pacientes"
            )
