"""
Implementación del repositorio de usuarios
"""

from typing import List, Optional
from uuid import UUID

from ...domain.interfaces.user_repository import IUserRepository
from ...domain.entities.user import User
from ..supabase.supabase_client import SupabaseClient
from ...core.logging import get_logger

logger = get_logger(__name__)


class UserRepository(IUserRepository):
    """
    Implementación del repositorio de usuarios usando Supabase.
    """
    
    TABLE_NAME = "users"
    
    def __init__(self, supabase_client: Optional[SupabaseClient] = None):
        self._client = supabase_client or SupabaseClient()
    
    async def get_by_id(self, user_id: UUID) -> Optional[User]:
        """Obtiene un usuario por su ID"""
        try:
            results = await self._client.select(
                self.TABLE_NAME,
                filters={"id": str(user_id)}
            )
            
            if results:
                return User.from_dict(results[0])
            return None
            
        except Exception as e:
            logger.error(f"Error en get_by_id: {e}")
            return None
    
    async def get_by_email(self, email: str) -> Optional[User]:
        """Obtiene un usuario por su email"""
        try:
            results = await self._client.select(
                self.TABLE_NAME,
                filters={"email": email.lower().strip()}
            )
            
            if results:
                return User.from_dict(results[0])
            return None
            
        except Exception as e:
            logger.error(f"Error en get_by_email: {e}")
            return None
    
    async def get_by_supabase_uid(self, uid: str) -> Optional[User]:
        """Obtiene un usuario por su UID de Supabase"""
        try:
            results = await self._client.select(
                self.TABLE_NAME,
                filters={"supabase_uid": uid}
            )
            
            if results:
                return User.from_dict(results[0])
            return None
            
        except Exception as e:
            logger.error(f"Error en get_by_supabase_uid: {e}")
            return None
    
    async def get_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Obtiene todos los usuarios con paginación"""
        try:
            results = await self._client.select(
                self.TABLE_NAME,
                order_by="created_at",
                ascending=False,
                limit=limit,
                offset=skip
            )
            
            return [User.from_dict(data) for data in results]
            
        except Exception as e:
            logger.error(f"Error en get_all: {e}")
            return []
    
    async def create(self, user: User) -> User:
        """Crea un nuevo usuario"""
        try:
            data = {
                "id": str(user.id),
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "phone": user.phone,
                "role": user.role,
                "is_active": user.is_active,
                "supabase_uid": user.supabase_uid,
                "created_at": user.created_at.isoformat() if user.created_at else None,
                "updated_at": user.updated_at.isoformat() if user.updated_at else None,
            }
            
            result = await self._client.insert(self.TABLE_NAME, data)
            return User.from_dict(result)
            
        except Exception as e:
            logger.error(f"Error en create: {e}")
            raise
    
    async def update(self, user: User) -> User:
        """Actualiza un usuario existente"""
        try:
            data = {
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "phone": user.phone,
                "role": user.role,
                "is_active": user.is_active,
                "updated_at": user.updated_at.isoformat() if user.updated_at else None,
                "last_login": user.last_login.isoformat() if user.last_login else None,
            }
            
            result = await self._client.update(
                self.TABLE_NAME,
                data,
                filters={"id": str(user.id)}
            )
            return User.from_dict(result)
            
        except Exception as e:
            logger.error(f"Error en update: {e}")
            raise
    
    async def delete(self, user_id: UUID) -> bool:
        """Elimina un usuario (soft delete)"""
        try:
            await self._client.update(
                self.TABLE_NAME,
                {"is_active": False, "deleted_at": "now()"},
                filters={"id": str(user_id)}
            )
            return True
        except Exception as e:
            logger.error(f"Error en delete: {e}")
            return False
    
    async def activate(self, user_id: UUID) -> bool:
        """Activa un usuario"""
        try:
            await self._client.update(
                self.TABLE_NAME,
                {"is_active": True},
                filters={"id": str(user_id)}
            )
            return True
        except Exception as e:
            logger.error(f"Error en activate: {e}")
            return False
    
    async def deactivate(self, user_id: UUID) -> bool:
        """Desactiva un usuario"""
        try:
            await self._client.update(
                self.TABLE_NAME,
                {"is_active": False},
                filters={"id": str(user_id)}
            )
            return True
        except Exception as e:
            logger.error(f"Error en deactivate: {e}")
            return False
    
    async def count(self) -> int:
        """Cuenta el total de usuarios"""
        try:
            return await self._client.count(self.TABLE_NAME)
        except Exception as e:
            logger.error(f"Error en count: {e}")
            return 0
    
    async def exists_by_email(self, email: str, exclude_id: Optional[UUID] = None) -> bool:
        """Verifica si existe un usuario con el email dado"""
        try:
            filters = {"email": email.lower().strip()}
            results = await self._client.select(
                self.TABLE_NAME,
                columns="id",
                filters=filters
            )
            
            if not results:
                return False
            
            if exclude_id:
                # Si el único resultado es el que estamos excluyendo, no existe duplicado
                return any(r['id'] != str(exclude_id) for r in results)
            
            return True
            
        except Exception as e:
            logger.error(f"Error en exists_by_email: {e}")
            return False
    
    async def search(self, query: str, role: Optional[str] = None,
                     skip: int = 0, limit: int = 100) -> List[User]:
        """Busca usuarios por nombre o email"""
        try:
            # Nota: Supabase no soporta ILIKE directamente en el cliente Python
            # Usamos una búsqueda básica por ahora
            # Para búsquedas más avanzadas, usar una función RPC
            
            filters = {}
            if role:
                filters["role"] = role
            
            results = await self._client.select(
                self.TABLE_NAME,
                filters=filters,
                order_by="created_at",
                ascending=False,
                limit=limit,
                offset=skip
            )
            
            # Filtrar localmente por nombre o email
            query_lower = query.lower()
            filtered = [
                r for r in results
                if query_lower in r.get('email', '').lower()
                or query_lower in r.get('first_name', '').lower()
                or query_lower in r.get('last_name', '').lower()
            ]
            
            return [User.from_dict(data) for data in filtered]
            
        except Exception as e:
            logger.error(f"Error en search: {e}")
            return []
