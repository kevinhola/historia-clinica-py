"""
Implementación del repositorio de historias clínicas
"""

from typing import List, Optional
from uuid import UUID
from datetime import date

from ...domain.interfaces.historia_repository import IHistoriaRepository
from ...domain.entities.historia_clinica import HistoriaClinica
from ..supabase.supabase_client import SupabaseClient
from ...core.logging import get_logger

logger = get_logger(__name__)


class HistoriaRepository(IHistoriaRepository):
    """
    Implementación del repositorio de historias clínicas usando Supabase.
    """
    
    TABLE_NAME = "historias_clinicas"
    
    def __init__(self, supabase_client: Optional[SupabaseClient] = None):
        self._client = supabase_client or SupabaseClient()
    
    async def get_by_id(self, historia_id: UUID) -> Optional[HistoriaClinica]:
        """Obtiene una historia clínica por su ID"""
        try:
            results = await self._client.select(
                self.TABLE_NAME,
                filters={"id": str(historia_id)}
            )
            
            if results:
                return HistoriaClinica.from_dict(results[0])
            return None
            
        except Exception as e:
            logger.error(f"Error en get_by_id: {e}")
            return None
    
    async def get_by_patient(self, patient_id: UUID, skip: int = 0,
                             limit: int = 100) -> List[HistoriaClinica]:
        """Obtiene todas las historias clínicas de un paciente"""
        try:
            results = await self._client.select(
                self.TABLE_NAME,
                filters={"patient_id": str(patient_id)},
                order_by="consultation_date",
                ascending=False,
                limit=limit,
                offset=skip
            )
            
            return [HistoriaClinica.from_dict(data) for data in results]
            
        except Exception as e:
            logger.error(f"Error en get_by_patient: {e}")
            return []
    
    async def get_recent_by_patient(self, patient_id: UUID,
                                    limit: int = 5) -> List[HistoriaClinica]:
        """Obtiene las historias clínicas más recientes de un paciente"""
        return await self.get_by_patient(patient_id, skip=0, limit=limit)
    
    async def get_by_date_range(self, start_date: date, end_date: date,
                                 skip: int = 0, limit: int = 100) -> List[HistoriaClinica]:
        """Obtiene historias clínicas en un rango de fechas"""
        try:
            # Usar filtros de rango
            filters = {
                "consultation_date": ("gte", start_date.isoformat()),
            }
            
            results = await self._client.select(
                self.TABLE_NAME,
                filters=filters,
                order_by="consultation_date",
                ascending=False,
                limit=limit,
                offset=skip
            )
            
            # Filtrar por fecha final localmente
            filtered = [
                r for r in results
                if r.get('consultation_date', '') <= end_date.isoformat()
            ]
            
            return [HistoriaClinica.from_dict(data) for data in filtered]
            
        except Exception as e:
            logger.error(f"Error en get_by_date_range: {e}")
            return []
    
    async def get_by_doctor(self, doctor_id: UUID, skip: int = 0,
                            limit: int = 100) -> List[HistoriaClinica]:
        """Obtiene historias clínicas de un médico específico"""
        try:
            results = await self._client.select(
                self.TABLE_NAME,
                filters={"created_by": str(doctor_id)},
                order_by="consultation_date",
                ascending=False,
                limit=limit,
                offset=skip
            )
            
            return [HistoriaClinica.from_dict(data) for data in results]
            
        except Exception as e:
            logger.error(f"Error en get_by_doctor: {e}")
            return []
    
    async def create(self, historia: HistoriaClinica) -> HistoriaClinica:
        """Crea una nueva historia clínica"""
        try:
            data = {
                "id": str(historia.id),
                "patient_id": str(historia.patient_id),
                "consultation_date": historia.consultation_date.isoformat(),
                "consultation_type": historia.consultation_type,
                "reason_for_visit": historia.reason_for_visit,
                "current_illness": historia.current_illness,
                "blood_pressure": historia.blood_pressure,
                "heart_rate": historia.heart_rate,
                "respiratory_rate": historia.respiratory_rate,
                "temperature": historia.temperature,
                "weight": historia.weight,
                "height": historia.height,
                "oxygen_saturation": historia.oxygen_saturation,
                "physical_examination": historia.physical_examination,
                "diagnosis": historia.diagnosis,
                "secondary_diagnosis": historia.secondary_diagnosis,
                "treatment": historia.treatment,
                "medications": historia.medications,
                "indications": historia.indications,
                "rest_days": historia.rest_days,
                "follow_up": historia.follow_up,
                "next_appointment": historia.next_appointment.isoformat() if historia.next_appointment else None,
                "notes": historia.notes,
                "created_by": str(historia.created_by) if historia.created_by else None,
                "created_by_name": historia.created_by_name,
                "created_at": historia.created_at.isoformat() if historia.created_at else None,
                "updated_at": historia.updated_at.isoformat() if historia.updated_at else None,
            }
            
            result = await self._client.insert(self.TABLE_NAME, data)
            return HistoriaClinica.from_dict(result)
            
        except Exception as e:
            logger.error(f"Error en create: {e}")
            raise
    
    async def update(self, historia: HistoriaClinica) -> HistoriaClinica:
        """Actualiza una historia clínica existente"""
        try:
            data = {
                "consultation_date": historia.consultation_date.isoformat(),
                "consultation_type": historia.consultation_type,
                "reason_for_visit": historia.reason_for_visit,
                "current_illness": historia.current_illness,
                "blood_pressure": historia.blood_pressure,
                "heart_rate": historia.heart_rate,
                "respiratory_rate": historia.respiratory_rate,
                "temperature": historia.temperature,
                "weight": historia.weight,
                "height": historia.height,
                "oxygen_saturation": historia.oxygen_saturation,
                "physical_examination": historia.physical_examination,
                "diagnosis": historia.diagnosis,
                "secondary_diagnosis": historia.secondary_diagnosis,
                "treatment": historia.treatment,
                "medications": historia.medications,
                "indications": historia.indications,
                "rest_days": historia.rest_days,
                "follow_up": historia.follow_up,
                "next_appointment": historia.next_appointment.isoformat() if historia.next_appointment else None,
                "notes": historia.notes,
                "updated_at": historia.updated_at.isoformat() if historia.updated_at else None,
            }
            
            result = await self._client.update(
                self.TABLE_NAME,
                data,
                filters={"id": str(historia.id)}
            )
            return HistoriaClinica.from_dict(result)
            
        except Exception as e:
            logger.error(f"Error en update: {e}")
            raise
    
    async def delete(self, historia_id: UUID) -> bool:
        """Elimina una historia clínica"""
        try:
            await self._client.delete(
                self.TABLE_NAME,
                filters={"id": str(historia_id)}
            )
            return True
        except Exception as e:
            logger.error(f"Error en delete: {e}")
            return False
    
    async def count_by_patient(self, patient_id: UUID) -> int:
        """Cuenta el total de historias clínicas de un paciente"""
        try:
            return await self._client.count(
                self.TABLE_NAME,
                filters={"patient_id": str(patient_id)}
            )
        except Exception as e:
            logger.error(f"Error en count_by_patient: {e}")
            return 0
    
    async def count_by_doctor(self, doctor_id: UUID) -> int:
        """Cuenta el total de historias clínicas de un médico"""
        try:
            return await self._client.count(
                self.TABLE_NAME,
                filters={"created_by": str(doctor_id)}
            )
        except Exception as e:
            logger.error(f"Error en count_by_doctor: {e}")
            return 0
    
    async def get_last_by_patient(self, patient_id: UUID) -> Optional[HistoriaClinica]:
        """Obtiene la última historia clínica de un paciente"""
        try:
            results = await self._client.select(
                self.TABLE_NAME,
                filters={"patient_id": str(patient_id)},
                order_by="consultation_date",
                ascending=False,
                limit=1
            )
            
            if results:
                return HistoriaClinica.from_dict(results[0])
            return None
            
        except Exception as e:
            logger.error(f"Error en get_last_by_patient: {e}")
            return None
