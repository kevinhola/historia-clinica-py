"""
Caso de uso: Eliminar Usuario (Soft Delete)
"""

from dataclasses import dataclass
from typing import Optional
from uuid import UUID

from ....domain.interfaces.user_repository import IUserRepository
from ....core.dependency_container import get_container
from ....core.constants import Messages
from ....shared.exceptions.application_exceptions import AuthorizationException
from ....shared.exceptions.domain_exceptions import EntityNotFoundException


@dataclass
class DeleteUserRequest:
    """Request del caso de uso"""
    user_id: UUID
    deleted_by_role: str = ""


@dataclass
class DeleteUserResponse:
    """Response del caso de uso"""
    success: bool
    error_message: Optional[str] = None


class DeleteUserUseCase:
    """
    Caso de uso para eliminar (desactivar) un usuario.
    """
    
    def __init__(self, user_repository: Optional[IUserRepository] = None):
        container = get_container()
        self._user_repository = user_repository or container.resolve(IUserRepository)
    
    async def execute(self, request: DeleteUserRequest) -> DeleteUserResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: ID del usuario a eliminar
            
        Returns:
            Resultado de la operación
        """
        try:
            # 1. Verificar permisos
            if request.deleted_by_role != "administrador":
                raise AuthorizationException("Solo administradores pueden eliminar usuarios")
            
            # 2. Verificar que el usuario existe
            user = await self._user_repository.get_by_id(request.user_id)
            if not user:
                raise EntityNotFoundException("Usuario", str(request.user_id))
            
            # 3. Desactivar usuario (soft delete)
            success = await self._user_repository.deactivate(request.user_id)
            
            if success:
                return DeleteUserResponse(
                    success=True
                )
            else:
                return DeleteUserResponse(
                    success=False,
                    error_message="No se pudo eliminar el usuario"
                )
            
        except EntityNotFoundException as e:
            return DeleteUserResponse(
                success=False,
                error_message=str(e)
            )
        except AuthorizationException as e:
            return DeleteUserResponse(
                success=False,
                error_message=str(e)
            )
        except Exception as e:
            return DeleteUserResponse(
                success=False,
                error_message=Messages.ERROR_GENERIC
            )
