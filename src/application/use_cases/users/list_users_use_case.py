"""
Caso de uso: Listar Usuarios
"""

from dataclasses import dataclass
from typing import List, Optional

from ....domain.interfaces.user_repository import IUserRepository
from ....core.dependency_container import get_container
from ...dto.user_dto import UserResponseDTO


@dataclass
class ListUsersRequest:
    """Request del caso de uso"""
    skip: int = 0
    limit: int = 100
    role: Optional[str] = None
    search_query: Optional[str] = None


@dataclass
class ListUsersResponse:
    """Response del caso de uso"""
    success: bool
    users: List[UserResponseDTO]
    total: int
    error_message: Optional[str] = None


class ListUsersUseCase:
    """
    Caso de uso para listar usuarios con filtros opcionales.
    """
    
    def __init__(self, user_repository: Optional[IUserRepository] = None):
        container = get_container()
        self._user_repository = user_repository or container.resolve(IUserRepository)
    
    async def execute(self, request: ListUsersRequest) -> ListUsersResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: Parámetros de filtrado y paginación
            
        Returns:
            Lista de usuarios
        """
        try:
            users = []
            
            # Si hay búsqueda, usar método de búsqueda
            if request.search_query:
                users = await self._user_repository.search(
                    query=request.search_query,
                    role=request.role,
                    skip=request.skip,
                    limit=request.limit
                )
            else:
                # Listar todos
                users = await self._user_repository.get_all(
                    skip=request.skip,
                    limit=request.limit
                )
            
            # Filtrar por rol si se especificó
            if request.role:
                users = [u for u in users if u.role == request.role]
            
            # Convertir a DTOs
            user_dtos = [UserResponseDTO.from_entity(u) for u in users]
            
            # Contar total
            total = await self._user_repository.count()
            
            return ListUsersResponse(
                success=True,
                users=user_dtos,
                total=total
            )
            
        except Exception as e:
            return ListUsersResponse(
                success=False,
                users=[],
                total=0,
                error_message="Error al cargar usuarios"
            )
