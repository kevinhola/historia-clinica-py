"""
Caso de uso: Obtener Historias Clínicas de un Paciente
"""

from dataclasses import dataclass
from typing import List
from uuid import UUID

from ....domain.interfaces.historia_repository import IHistoriaRepository
from ....domain.interfaces.patient_repository import IPatientRepository
from ....core.dependency_container import get_container
from ...dto.historia_dto import HistoriaResponseDTO
from ....shared.exceptions.domain_exceptions import EntityNotFoundException


@dataclass
class GetPatientHistoriesRequest:
    """Request del caso de uso"""
    patient_id: UUID
    skip: int = 0
    limit: int = 100


@dataclass
class GetPatientHistoriesResponse:
    """Response del caso de uso"""
    success: bool
    histories: List[HistoriaResponseDTO]
    total: int
    error_message: str = ""


class GetPatientHistoriesUseCase:
    """
    Caso de uso para obtener todas las historias clínicas de un paciente.
    """
    
    def __init__(
        self,
        historia_repository: Optional[IHistoriaRepository] = None,
        patient_repository: Optional[IPatientRepository] = None
    ):
        container = get_container()
        self._historia_repository = historia_repository or container.resolve(IHistoriaRepository)
        self._patient_repository = patient_repository or container.resolve(IPatientRepository)
    
    async def execute(self, request: GetPatientHistoriesRequest) -> GetPatientHistoriesResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: ID del paciente
            
        Returns:
            Lista de historias clínicas del paciente
        """
        try:
            # 1. Verificar que el paciente existe
            patient = await self._patient_repository.get_by_id(request.patient_id)
            if not patient:
                raise EntityNotFoundException("Paciente", str(request.patient_id))
            
            # 2. Obtener historias
            histories = await self._historia_repository.get_by_patient(
                patient_id=request.patient_id,
                skip=request.skip,
                limit=request.limit
            )
            
            history_dtos = [HistoriaResponseDTO.from_entity(h) for h in histories]
            total = await self._historia_repository.count_by_patient(request.patient_id)
            
            return GetPatientHistoriesResponse(
                success=True,
                histories=history_dtos,
                total=total
            )
            
        except EntityNotFoundException as e:
            return GetPatientHistoriesResponse(
                success=False,
                histories=[],
                total=0,
                error_message=str(e)
            )
        except Exception as e:
            return GetPatientHistoriesResponse(
                success=False,
                histories=[],
                total=0,
                error_message="Error al cargar las historias clínicas"
            )
