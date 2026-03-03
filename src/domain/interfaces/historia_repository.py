"""
Interfaz del repositorio de historias clínicas
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from datetime import date

from ..entities.historia_clinica import HistoriaClinica


class IHistoriaRepository(ABC):
    """
    Contrato para el repositorio de historias clínicas.
    Define las operaciones disponibles sin especificar la implementación.
    """
    
    @abstractmethod
    async def get_by_id(self, historia_id: UUID) -> Optional[HistoriaClinica]:
        """Obtiene una historia clínica por su ID"""
        pass
    
    @abstractmethod
    async def get_by_patient(self, patient_id: UUID, skip: int = 0, 
                             limit: int = 100) -> List[HistoriaClinica]:
        """Obtiene todas las historias clínicas de un paciente"""
        pass
    
    @abstractmethod
    async def get_recent_by_patient(self, patient_id: UUID, 
                                    limit: int = 5) -> List[HistoriaClinica]:
        """Obtiene las historias clínicas más recientes de un paciente"""
        pass
    
    @abstractmethod
    async def get_by_date_range(self, start_date: date, end_date: date,
                                 skip: int = 0, limit: int = 100) -> List[HistoriaClinica]:
        """Obtiene historias clínicas en un rango de fechas"""
        pass
    
    @abstractmethod
    async def get_by_doctor(self, doctor_id: UUID, skip: int = 0, 
                            limit: int = 100) -> List[HistoriaClinica]:
        """Obtiene historias clínicas de un médico específico"""
        pass
    
    @abstractmethod
    async def create(self, historia: HistoriaClinica) -> HistoriaClinica:
        """Crea una nueva historia clínica"""
        pass
    
    @abstractmethod
    async def update(self, historia: HistoriaClinica) -> HistoriaClinica:
        """Actualiza una historia clínica existente"""
        pass
    
    @abstractmethod
    async def delete(self, historia_id: UUID) -> bool:
        """Elimina una historia clínica"""
        pass
    
    @abstractmethod
    async def count_by_patient(self, patient_id: UUID) -> int:
        """Cuenta el total de historias clínicas de un paciente"""
        pass
    
    @abstractmethod
    async def count_by_doctor(self, doctor_id: UUID) -> int:
        """Cuenta el total de historias clínicas de un médico"""
        pass
    
    @abstractmethod
    async def get_last_by_patient(self, patient_id: UUID) -> Optional[HistoriaClinica]:
        """Obtiene la última historia clínica de un paciente"""
        pass
