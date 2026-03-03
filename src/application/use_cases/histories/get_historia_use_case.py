"""
Caso de uso: Obtener Historia Clínica
"""

from dataclasses import dataclass
from typing import Optional
from uuid import UUID

from ....domain.interfaces.historia_repository import IHistoriaRepository
from ....core.dependency_container import get_container
from ...dto.historia_dto import HistoriaResponseDTO
from ....shared.exceptions.domain_exceptions import EntityNotFoundException


@dataclass
class GetHistoriaRequest:
    """Request del caso de uso"""
    historia_id: UUID


@dataclass
class GetHistoriaResponse:
    """Response del caso de uso"""
    success: bool
    historia: Optional[HistoriaResponseDTO] = None
    error_message: Optional[str] = None


class GetHistoriaUseCase:
    """
    Caso de uso para obtener una historia clínica por su ID.
    """
    
    def __init__(self, historia_repository: Optional[IHistoriaRepository] = None):
        container = get_container()
        self._historia_repository = historia_repository or container.resolve(IHistoriaRepository)
    
    async def execute(self, request: GetHistoriaRequest) -> GetHistoriaResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: ID de la historia clínica
            
        Returns:
            Datos de la historia clínica
        """
        try:
            historia = await self._historia_repository.get_by_id(request.historia_id)
            
            if not historia:
                raise EntityNotFoundException("Historia clínica", str(request.historia_id))
            
            return GetHistoriaResponse(
                success=True,
                historia=HistoriaResponseDTO.from_entity(historia)
            )
            
        except EntityNotFoundException as e:
            return GetHistoriaResponse(
                success=False,
                error_message=str(e)
            )
        except Exception as e:
            return GetHistoriaResponse(
                success=False,
                error_message="Error al obtener la historia clínica"
            )
