"""
Interfaz del repositorio de pacientes
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID

from ..entities.patient import Patient


class IPatientRepository(ABC):
    """
    Contrato para el repositorio de pacientes.
    Define las operaciones disponibles sin especificar la implementación.
    """
    
    @abstractmethod
    async def get_by_id(self, patient_id: UUID) -> Optional[Patient]:
        """Obtiene un paciente por su ID"""
        pass
    
    @abstractmethod
    async def get_by_document(self, document_type: str, document_number: str) -> Optional[Patient]:
        """Obtiene un paciente por su documento"""
        pass
    
    @abstractmethod
    async def get_all(self, skip: int = 0, limit: int = 100, 
                      only_active: bool = True) -> List[Patient]:
        """Obtiene todos los pacientes con paginación"""
        pass
    
    @abstractmethod
    async def create(self, patient: Patient) -> Patient:
        """Crea un nuevo paciente"""
        pass
    
    @abstractmethod
    async def update(self, patient: Patient) -> Patient:
        """Actualiza un paciente existente"""
        pass
    
    @abstractmethod
    async def delete(self, patient_id: UUID) -> bool:
        """Elimina un paciente (soft delete)"""
        pass
    
    @abstractmethod
    async def count(self, only_active: bool = True) -> int:
        """Cuenta el total de pacientes"""
        pass
    
    @abstractmethod
    async def exists_by_document(self, document_type: str, document_number: str,
                                  exclude_id: Optional[UUID] = None) -> bool:
        """Verifica si existe un paciente con el documento dado"""
        pass
    
    @abstractmethod
    async def search(self, query: str, skip: int = 0, 
                     limit: int = 100) -> List[Patient]:
        """Busca pacientes por nombre o documento"""
        pass
    
    @abstractmethod
    async def get_recent(self, limit: int = 10) -> List[Patient]:
        """Obtiene los pacientes más recientes"""
        pass
