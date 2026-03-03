"""
Caso de uso: Actualizar Historia Clínica
"""

from dataclasses import dataclass
from typing import Optional
from datetime import date
from uuid import UUID

from ....domain.interfaces.historia_repository import IHistoriaRepository
from ....core.dependency_container import get_container
from ....core.constants import Messages
from ...dto.historia_dto import HistoriaUpdateDTO, HistoriaResponseDTO
from ....shared.exceptions.domain_exceptions import EntityNotFoundException


@dataclass
class UpdateHistoriaRequest:
    """Request del caso de uso"""
    historia_id: UUID
    consultation_type: Optional[str] = None
    reason_for_visit: Optional[str] = None
    current_illness: Optional[str] = None
    blood_pressure: Optional[str] = None
    heart_rate: Optional[int] = None
    respiratory_rate: Optional[int] = None
    temperature: Optional[float] = None
    weight: Optional[float] = None
    height: Optional[float] = None
    oxygen_saturation: Optional[int] = None
    physical_examination: Optional[str] = None
    diagnosis: Optional[str] = None
    secondary_diagnosis: Optional[str] = None
    treatment: Optional[str] = None
    medications: Optional[str] = None
    indications: Optional[str] = None
    rest_days: Optional[int] = None
    follow_up: Optional[str] = None
    next_appointment: Optional[date] = None
    notes: Optional[str] = None


@dataclass
class UpdateHistoriaResponse:
    """Response del caso de uso"""
    success: bool
    historia: Optional[HistoriaResponseDTO] = None
    error_message: Optional[str] = None


class UpdateHistoriaUseCase:
    """
    Caso de uso para actualizar una historia clínica.
    """
    
    def __init__(self, historia_repository: Optional[IHistoriaRepository] = None):
        container = get_container()
        self._historia_repository = historia_repository or container.resolve(IHistoriaRepository)
    
    async def execute(self, request: UpdateHistoriaRequest) -> UpdateHistoriaResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: Datos de actualización
            
        Returns:
            Resultado de la operación
        """
        try:
            # 1. Buscar historia
            historia = await self._historia_repository.get_by_id(request.historia_id)
            if not historia:
                raise EntityNotFoundException("Historia clínica", str(request.historia_id))
            
            # 2. Actualizar campos
            if request.consultation_type is not None:
                historia.consultation_type = request.consultation_type
            if request.reason_for_visit is not None:
                historia.reason_for_visit = request.reason_for_visit
            if request.current_illness is not None:
                historia.current_illness = request.current_illness
            if request.blood_pressure is not None:
                historia.blood_pressure = request.blood_pressure
            if request.heart_rate is not None:
                historia.heart_rate = request.heart_rate
            if request.respiratory_rate is not None:
                historia.respiratory_rate = request.respiratory_rate
            if request.temperature is not None:
                historia.temperature = request.temperature
            if request.weight is not None:
                historia.weight = request.weight
            if request.height is not None:
                historia.height = request.height
            if request.oxygen_saturation is not None:
                historia.oxygen_saturation = request.oxygen_saturation
            if request.physical_examination is not None:
                historia.physical_examination = request.physical_examination
            if request.diagnosis is not None:
                historia.diagnosis = request.diagnosis
            if request.secondary_diagnosis is not None:
                historia.secondary_diagnosis = request.secondary_diagnosis
            if request.treatment is not None:
                historia.treatment = request.treatment
            if request.medications is not None:
                historia.medications = request.medications
            if request.indications is not None:
                historia.indications = request.indications
            if request.rest_days is not None:
                historia.rest_days = request.rest_days
            if request.follow_up is not None:
                historia.follow_up = request.follow_up
            if request.next_appointment is not None:
                historia.next_appointment = request.next_appointment
            if request.notes is not None:
                historia.notes = request.notes
            
            historia.updated_at = __import__('datetime').datetime.now()
            
            # 3. Validar y guardar
            historia.validate()
            updated_historia = await self._historia_repository.update(historia)
            
            # 4. Retornar respuesta
            return UpdateHistoriaResponse(
                success=True,
                historia=HistoriaResponseDTO.from_entity(updated_historia)
            )
            
        except EntityNotFoundException as e:
            return UpdateHistoriaResponse(
                success=False,
                error_message=str(e)
            )
        except Exception as e:
            return UpdateHistoriaResponse(
                success=False,
                error_message=Messages.ERROR_GENERIC
            )
