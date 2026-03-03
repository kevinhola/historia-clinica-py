"""
Caso de uso: Activar/Desactivar Usuario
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
class ToggleUserStatusRequest:
    """Request del caso de uso"""
    user_id: UUID
    activate: bool  # True = activar, False = desactivar
    updated_by_role: str = ""


@dataclass
class ToggleUserStatusResponse:
    """Response del caso de uso"""
    success: bool
    is_active: bool = False
    error_message: Optional[str] = None


class ToggleUserStatusUseCase:
    """
    Caso de uso para activar o desactivar un usuario.
    """
    
    def __init__(self, user_repository: Optional[IUserRepository] = None):
        container = get_container()
        self._user_repository = user_repository or container.resolve(IUserRepository)
    
    async def execute(self, request: ToggleUserStatusRequest) -> ToggleUserStatusResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: ID del usuario y acción a realizar
            
        Returns:
            Resultado de la operación
        """
        try:
            # 1. Verificar permisos
            if request.updated_by_role != "administrador":
                raise AuthorizationException("Solo administradores pueden cambiar el estado de usuarios")
            
            # 2. Verificar que el usuario existe
            user = await self._user_repository.get_by_id(request.user_id)
            if not user:
                raise EntityNotFoundException("Usuario", str(request.user_id))
            
            # 3. Activar o desactivar
            if request.activate:
                success = await self._user_repository.activate(request.user_id)
            else:
                success = await self._user_repository.deactivate(request.user_id)
            
            if success:
                return ToggleUserStatusResponse(
                    success=True,
                    is_active=request.activate
                )
            else:
                return ToggleUserStatusResponse(
                    success=False,
                    is_active=not request.activate,
                    error_message="No se pudo cambiar el estado del usuario"
                )
            
        except EntityNotFoundException as e:
            return ToggleUserStatusResponse(
                success=False,
                error_message=str(e)
            )
        except AuthorizationException as e:
            return ToggleUserStatusResponse(
                success=False,
                error_message=str(e)
            )
        except Exception as e:
            return ToggleUserStatusResponse(
                success=False,
                error_message=Messages.ERROR_GENERIC
            )
