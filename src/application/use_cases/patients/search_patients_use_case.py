"""
Caso de uso: Buscar Pacientes
"""

from dataclasses import dataclass
from typing import List

from ....domain.interfaces.patient_repository import IPatientRepository
from ....core.dependency_container import get_container
from ...dto.patient_dto import PatientResponseDTO


@dataclass
class SearchPatientsRequest:
    """Request del caso de uso"""
    query: str
    skip: int = 0
    limit: int = 100


@dataclass
class SearchPatientsResponse:
    """Response del caso de uso"""
    success: bool
    patients: List[PatientResponseDTO]
    total: int
    error_message: str = ""


class SearchPatientsUseCase:
    """
    Caso de uso para buscar pacientes por nombre o documento.
    """
    
    def __init__(self, patient_repository: Optional[IPatientRepository] = None):
        container = get_container()
        self._patient_repository = patient_repository or container.resolve(IPatientRepository)
    
    async def execute(self, request: SearchPatientsRequest) -> SearchPatientsResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: Query de búsqueda
            
        Returns:
            Lista de pacientes encontrados
        """
        try:
            if not request.query.strip():
                # Si no hay query, devolver todos
                patients = await self._patient_repository.get_all(
                    skip=request.skip,
                    limit=request.limit
                )
            else:
                patients = await self._patient_repository.search(
                    query=request.query,
                    skip=request.skip,
                    limit=request.limit
                )
            
            patient_dtos = [PatientResponseDTO.from_entity(p) for p in patients]
            
            return SearchPatientsResponse(
                success=True,
                patients=patient_dtos,
                total=len(patient_dtos)
            )
            
        except Exception as e:
            return SearchPatientsResponse(
                success=False,
                patients=[],
                total=0,
                error_message="Error al buscar pacientes"
            )
