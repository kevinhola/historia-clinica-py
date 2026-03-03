"""
Implementación del repositorio de pacientes
"""

from typing import List, Optional
from uuid import UUID

from ...domain.interfaces.patient_repository import IPatientRepository
from ...domain.entities.patient import Patient
from ..supabase.supabase_client import SupabaseClient
from ...core.logging import get_logger

logger = get_logger(__name__)


class PatientRepository(IPatientRepository):
    """
    Implementación del repositorio de pacientes usando Supabase.
    """
    
    TABLE_NAME = "patients"
    
    def __init__(self, supabase_client: Optional[SupabaseClient] = None):
        self._client = supabase_client or SupabaseClient()
    
    async def get_by_id(self, patient_id: UUID) -> Optional[Patient]:
        """Obtiene un paciente por su ID"""
        try:
            results = await self._client.select(
                self.TABLE_NAME,
                filters={"id": str(patient_id)}
            )
            
            if results:
                return Patient.from_dict(results[0])
            return None
            
        except Exception as e:
            logger.error(f"Error en get_by_id: {e}")
            return None
    
    async def get_by_document(self, document_type: str, 
                              document_number: str) -> Optional[Patient]:
        """Obtiene un paciente por su documento"""
        try:
            results = await self._client.select(
                self.TABLE_NAME,
                filters={
                    "document_type": document_type,
                    "document_number": document_number.upper().strip()
                }
            )
            
            if results:
                return Patient.from_dict(results[0])
            return None
            
        except Exception as e:
            logger.error(f"Error en get_by_document: {e}")
            return None
    
    async def get_all(self, skip: int = 0, limit: int = 100,
                      only_active: bool = True) -> List[Patient]:
        """Obtiene todos los pacientes con paginación"""
        try:
            filters = {}
            if only_active:
                filters["is_active"] = True
            
            results = await self._client.select(
                self.TABLE_NAME,
                filters=filters,
                order_by="created_at",
                ascending=False,
                limit=limit,
                offset=skip
            )
            
            return [Patient.from_dict(data) for data in results]
            
        except Exception as e:
            logger.error(f"Error en get_all: {e}")
            return []
    
    async def create(self, patient: Patient) -> Patient:
        """Crea un nuevo paciente"""
        try:
            data = {
                "id": str(patient.id),
                "document_type": patient.document_type,
                "document_number": patient.document_number.upper().strip(),
                "first_name": patient.first_name,
                "last_name": patient.last_name,
                "birth_date": patient.birth_date.isoformat() if patient.birth_date else None,
                "gender": patient.gender,
                "marital_status": patient.marital_status,
                "blood_type": patient.blood_type,
                "phone": patient.phone,
                "email": patient.email.lower().strip() if patient.email else None,
                "address": patient.address,
                "city": patient.city,
                "emergency_contact_name": patient.emergency_contact_name,
                "emergency_contact_phone": patient.emergency_contact_phone,
                "allergies": patient.allergies,
                "chronic_conditions": patient.chronic_conditions,
                "current_medications": patient.current_medications,
                "is_active": patient.is_active,
                "created_by": str(patient.created_by) if patient.created_by else None,
                "created_at": patient.created_at.isoformat() if patient.created_at else None,
                "updated_at": patient.updated_at.isoformat() if patient.updated_at else None,
            }
            
            result = await self._client.insert(self.TABLE_NAME, data)
            return Patient.from_dict(result)
            
        except Exception as e:
            logger.error(f"Error en create: {e}")
            raise
    
    async def update(self, patient: Patient) -> Patient:
        """Actualiza un paciente existente"""
        try:
            data = {
                "document_type": patient.document_type,
                "document_number": patient.document_number.upper().strip(),
                "first_name": patient.first_name,
                "last_name": patient.last_name,
                "birth_date": patient.birth_date.isoformat() if patient.birth_date else None,
                "gender": patient.gender,
                "marital_status": patient.marital_status,
                "blood_type": patient.blood_type,
                "phone": patient.phone,
                "email": patient.email.lower().strip() if patient.email else None,
                "address": patient.address,
                "city": patient.city,
                "emergency_contact_name": patient.emergency_contact_name,
                "emergency_contact_phone": patient.emergency_contact_phone,
                "allergies": patient.allergies,
                "chronic_conditions": patient.chronic_conditions,
                "current_medications": patient.current_medications,
                "is_active": patient.is_active,
                "updated_at": patient.updated_at.isoformat() if patient.updated_at else None,
            }
            
            result = await self._client.update(
                self.TABLE_NAME,
                data,
                filters={"id": str(patient.id)}
            )
            return Patient.from_dict(result)
            
        except Exception as e:
            logger.error(f"Error en update: {e}")
            raise
    
    async def delete(self, patient_id: UUID) -> bool:
        """Elimina un paciente (soft delete)"""
        try:
            await self._client.update(
                self.TABLE_NAME,
                {"is_active": False},
                filters={"id": str(patient_id)}
            )
            return True
        except Exception as e:
            logger.error(f"Error en delete: {e}")
            return False
    
    async def count(self, only_active: bool = True) -> int:
        """Cuenta el total de pacientes"""
        try:
            filters = {"is_active": True} if only_active else {}
            return await self._client.count(self.TABLE_NAME, filters)
        except Exception as e:
            logger.error(f"Error en count: {e}")
            return 0
    
    async def exists_by_document(self, document_type: str, document_number: str,
                                  exclude_id: Optional[UUID] = None) -> bool:
        """Verifica si existe un paciente con el documento dado"""
        try:
            filters = {
                "document_type": document_type,
                "document_number": document_number.upper().strip()
            }
            
            results = await self._client.select(
                self.TABLE_NAME,
                columns="id",
                filters=filters
            )
            
            if not results:
                return False
            
            if exclude_id:
                return any(r['id'] != str(exclude_id) for r in results)
            
            return True
            
        except Exception as e:
            logger.error(f"Error en exists_by_document: {e}")
            return False
    
    async def search(self, query: str, skip: int = 0,
                     limit: int = 100) -> List[Patient]:
        """Busca pacientes por nombre o documento"""
        try:
            # Búsqueda básica - en producción usar RPC para búsqueda full-text
            results = await self._client.select(
                self.TABLE_NAME,
                filters={"is_active": True},
                order_by="created_at",
                ascending=False,
                limit=limit * 3,  # Traer más para filtrar
                offset=skip
            )
            
            # Filtrar localmente
            query_lower = query.lower()
            filtered = [
                r for r in results
                if query_lower in r.get('first_name', '').lower()
                or query_lower in r.get('last_name', '').lower()
                or query_lower in r.get('document_number', '').lower()
                or query_lower in r.get('email', '').lower()
            ]
            
            # Aplicar límite después del filtrado
            return [Patient.from_dict(data) for data in filtered[:limit]]
            
        except Exception as e:
            logger.error(f"Error en search: {e}")
            return []
    
    async def get_recent(self, limit: int = 10) -> List[Patient]:
        """Obtiene los pacientes más recientes"""
        try:
            results = await self._client.select(
                self.TABLE_NAME,
                filters={"is_active": True},
                order_by="created_at",
                ascending=False,
                limit=limit
            )
            
            return [Patient.from_dict(data) for data in results]
            
        except Exception as e:
            logger.error(f"Error en get_recent: {e}")
            return []
