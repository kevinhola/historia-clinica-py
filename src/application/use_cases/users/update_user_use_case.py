"""
Caso de uso: Actualizar Usuario
"""

from dataclasses import dataclass
from typing import Optional
from uuid import UUID

from ....domain.interfaces.user_repository import IUserRepository
from ....domain.entities.user import User
from ....core.dependency_container import get_container
from ....core.constants import Messages
from ...dto.user_dto import UserUpdateDTO, UserResponseDTO
from ....shared.exceptions.application_exceptions import AuthorizationException
from ....shared.exceptions.domain_exceptions import EntityNotFoundException


@dataclass
class UpdateUserRequest:
    """Request del caso de uso"""
    user_id: UUID
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None
    updated_by_role: str = ""


@dataclass
class UpdateUserResponse:
    """Response del caso de uso"""
    success: bool
    user: Optional[UserResponseDTO] = None
    error_message: Optional[str] = None


class UpdateUserUseCase:
    """
    Caso de uso para actualizar un usuario.
    """
    
    def __init__(self, user_repository: Optional[IUserRepository] = None):
        container = get_container()
        self._user_repository = user_repository or container.resolve(IUserRepository)
    
    async def execute(self, request: UpdateUserRequest) -> UpdateUserResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: Datos de actualización
            
        Returns:
            Resultado de la operación
        """
        try:
            # 1. Verificar permisos
            if request.updated_by_role != "administrador":
                raise AuthorizationException("Solo administradores pueden actualizar usuarios")
            
            # 2. Buscar usuario
            user = await self._user_repository.get_by_id(request.user_id)
            if not user:
                raise EntityNotFoundException("Usuario", str(request.user_id))
            
            # 3. Validar DTO
            dto = UserUpdateDTO(
                first_name=request.first_name,
                last_name=request.last_name,
                phone=request.phone,
                role=request.role,
                is_active=request.is_active
            )
            
            validation_errors = dto.validate()
            if validation_errors:
                return UpdateUserResponse(
                    success=False,
                    error_message="; ".join(validation_errors)
                )
            
            # 4. Actualizar campos
            if dto.first_name is not None:
                user.first_name = dto.first_name
            if dto.last_name is not None:
                user.last_name = dto.last_name
            if dto.phone is not None:
                user.phone = dto.phone
            if dto.role is not None:
                user.role = dto.role
            if dto.is_active is not None:
                user.is_active = dto.is_active
            
            user.updated_at = __import__('datetime').datetime.now()
            
            # 5. Guardar
            updated_user = await self._user_repository.update(user)
            
            # 6. Retornar respuesta
            return UpdateUserResponse(
                success=True,
                user=UserResponseDTO.from_entity(updated_user)
            )
            
        except EntityNotFoundException as e:
            return UpdateUserResponse(
                success=False,
                error_message=str(e)
            )
        except AuthorizationException as e:
            return UpdateUserResponse(
                success=False,
                error_message=str(e)
            )
        except Exception as e:
            return UpdateUserResponse(
                success=False,
                error_message=Messages.ERROR_GENERIC
            )
