"""
Caso de uso: Crear Historia Clínica
"""

from dataclasses import dataclass
from typing import Optional
from datetime import date
from uuid import UUID

from ....domain.interfaces.historia_repository import IHistoriaRepository
from ....domain.interfaces.patient_repository import IPatientRepository
from ....domain.entities.historia_clinica import HistoriaClinica
from ....core.dependency_container import get_container
from ....core.constants import Messages
from ...dto.historia_dto import HistoriaCreateDTO, HistoriaResponseDTO
from ....shared.exceptions.domain_exceptions import EntityNotFoundException


@dataclass
class CreateHistoriaRequest:
    """Request del caso de uso"""
    patient_id: UUID
    consultation_date: date
    consultation_type: str = "Consulta general"
    reason_for_visit: str = ""
    current_illness: str = ""
    blood_pressure: Optional[str] = None
    heart_rate: Optional[int] = None
    respiratory_rate: Optional[int] = None
    temperature: Optional[float] = None
    weight: Optional[float] = None
    height: Optional[float] = None
    oxygen_saturation: Optional[int] = None
    physical_examination: str = ""
    diagnosis: str = ""
    secondary_diagnosis: str = ""
    treatment: str = ""
    medications: str = ""
    indications: str = ""
    rest_days: Optional[int] = None
    follow_up: Optional[str] = None
    next_appointment: Optional[date] = None
    notes: str = ""
    created_by: Optional[UUID] = None
    created_by_name: str = ""


@dataclass
class CreateHistoriaResponse:
    """Response del caso de uso"""
    success: bool
    historia: Optional[HistoriaResponseDTO] = None
    error_message: Optional[str] = None


class CreateHistoriaUseCase:
    """
    Caso de uso para crear una nueva historia clínica.
    """
    
    def __init__(
        self,
        historia_repository: Optional[IHistoriaRepository] = None,
        patient_repository: Optional[IPatientRepository] = None
    ):
        container = get_container()
        self._historia_repository = historia_repository or container.resolve(IHistoriaRepository)
        self._patient_repository = patient_repository or container.resolve(IPatientRepository)
    
    async def execute(self, request: CreateHistoriaRequest) -> CreateHistoriaResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: Datos de la historia clínica a crear
            
        Returns:
            Resultado de la operación
        """
        try:
            # 1. Verificar que el paciente existe
            patient = await self._patient_repository.get_by_id(request.patient_id)
            if not patient:
                raise EntityNotFoundException("Paciente", str(request.patient_id))
            
            # 2. Validar DTO
            dto = HistoriaCreateDTO(
                patient_id=request.patient_id,
                consultation_date=request.consultation_date,
                consultation_type=request.consultation_type,
                reason_for_visit=request.reason_for_visit.strip(),
                current_illness=request.current_illness,
                blood_pressure=request.blood_pressure,
                heart_rate=request.heart_rate,
                respiratory_rate=request.respiratory_rate,
                temperature=request.temperature,
                weight=request.weight,
                height=request.height,
                oxygen_saturation=request.oxygen_saturation,
                physical_examination=request.physical_examination,
                diagnosis=request.diagnosis,
                secondary_diagnosis=request.secondary_diagnosis,
                treatment=request.treatment,
                medications=request.medications,
                indications=request.indications,
                rest_days=request.rest_days,
                follow_up=request.follow_up,
                next_appointment=request.next_appointment,
                notes=request.notes
            )
            
            validation_errors = dto.validate()
            if validation_errors:
                return CreateHistoriaResponse(
                    success=False,
                    error_message="; ".join(validation_errors)
                )
            
            # 3. Crear historia clínica
            historia = HistoriaClinica.create(
                patient_id=request.patient_id,
                reason_for_visit=request.reason_for_visit.strip(),
                created_by=request.created_by,
                created_by_name=request.created_by_name,
                consultation_date=request.consultation_date,
                consultation_type=request.consultation_type,
                current_illness=request.current_illness,
                blood_pressure=request.blood_pressure,
                heart_rate=request.heart_rate,
                respiratory_rate=request.respiratory_rate,
                temperature=request.temperature,
                weight=request.weight,
                height=request.height,
                oxygen_saturation=request.oxygen_saturation,
                physical_examination=request.physical_examination,
                diagnosis=request.diagnosis,
                secondary_diagnosis=request.secondary_diagnosis,
                treatment=request.treatment,
                medications=request.medications,
                indications=request.indications,
                rest_days=request.rest_days,
                follow_up=request.follow_up,
                next_appointment=request.next_appointment,
                notes=request.notes
            )
            
            created_historia = await self._historia_repository.create(historia)
            
            # 4. Retornar respuesta
            return CreateHistoriaResponse(
                success=True,
                historia=HistoriaResponseDTO.from_entity(created_historia)
            )
            
        except EntityNotFoundException as e:
            return CreateHistoriaResponse(
                success=False,
                error_message=str(e)
            )
        except Exception as e:
            return CreateHistoriaResponse(
                success=False,
                error_message=Messages.ERROR_GENERIC
            )
