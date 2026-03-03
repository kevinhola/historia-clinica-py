"""
Interfaz del repositorio de usuarios
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID

from ..entities.user import User


class IUserRepository(ABC):
    """
    Contrato para el repositorio de usuarios.
    Define las operaciones disponibles sin especificar la implementación.
    """
    
    @abstractmethod
    async def get_by_id(self, user_id: UUID) -> Optional[User]:
        """Obtiene un usuario por su ID"""
        pass
    
    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]:
        """Obtiene un usuario por su email"""
        pass
    
    @abstractmethod
    async def get_by_supabase_uid(self, uid: str) -> Optional[User]:
        """Obtiene un usuario por su UID de Supabase"""
        pass
    
    @abstractmethod
    async def get_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Obtiene todos los usuarios con paginación"""
        pass
    
    @abstractmethod
    async def create(self, user: User) -> User:
        """Crea un nuevo usuario"""
        pass
    
    @abstractmethod
    async def update(self, user: User) -> User:
        """Actualiza un usuario existente"""
        pass
    
    @abstractmethod
    async def delete(self, user_id: UUID) -> bool:
        """Elimina un usuario (soft delete)"""
        pass
    
    @abstractmethod
    async def activate(self, user_id: UUID) -> bool:
        """Activa un usuario"""
        pass
    
    @abstractmethod
    async def deactivate(self, user_id: UUID) -> bool:
        """Desactiva un usuario"""
        pass
    
    @abstractmethod
    async def count(self) -> int:
        """Cuenta el total de usuarios"""
        pass
    
    @abstractmethod
    async def exists_by_email(self, email: str, exclude_id: Optional[UUID] = None) -> bool:
        """Verifica si existe un usuario con el email dado"""
        pass
    
    @abstractmethod
    async def search(self, query: str, role: Optional[str] = None, 
                     skip: int = 0, limit: int = 100) -> List[User]:
        """Busca usuarios por nombre o email"""
        pass
