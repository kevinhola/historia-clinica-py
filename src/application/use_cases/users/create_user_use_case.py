"""
Caso de uso: Crear Usuario
"""

from dataclasses import dataclass
from typing import Optional

from ....domain.interfaces.user_repository import IUserRepository
from ....domain.interfaces.auth_service import IAuthService
from ....domain.entities.user import User
from ....core.dependency_container import get_container
from ....core.constants import Messages
from ...dto.user_dto import UserCreateDTO, UserResponseDTO
from ....shared.exceptions.application_exceptions import AuthorizationException
from ....shared.exceptions.domain_exceptions import DuplicateEntityException


@dataclass
class CreateUserRequest:
    """Request del caso de uso"""
    email: str
    password: str
    first_name: str
    last_name: str
    role: str
    phone: Optional[str] = None
    created_by_role: str = ""  # Rol del usuario que crea


@dataclass
class CreateUserResponse:
    """Response del caso de uso"""
    success: bool
    user: Optional[UserResponseDTO] = None
    error_message: Optional[str] = None


class CreateUserUseCase:
    """
    Caso de uso para crear un nuevo usuario.
    Solo administradores pueden crear usuarios.
    """
    
    def __init__(
        self,
        user_repository: Optional[IUserRepository] = None,
        auth_service: Optional[IAuthService] = None
    ):
        container = get_container()
        self._user_repository = user_repository or container.resolve(IUserRepository)
        self._auth_service = auth_service or container.resolve(IAuthService)
    
    async def execute(self, request: CreateUserRequest) -> CreateUserResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: Datos del usuario a crear
            
        Returns:
            Resultado de la operación
        """
        try:
            # 1. Verificar permisos
            if request.created_by_role != "administrador":
                raise AuthorizationException("Solo administradores pueden crear usuarios")
            
            # 2. Validar DTO
            dto = UserCreateDTO(
                email=request.email.lower().strip(),
                password=request.password,
                first_name=request.first_name.strip(),
                last_name=request.last_name.strip(),
                role=request.role,
                phone=request.phone
            )
            
            validation_errors = dto.validate()
            if validation_errors:
                return CreateUserResponse(
                    success=False,
                    error_message="; ".join(validation_errors)
                )
            
            # 3. Verificar que no exista el email
            exists = await self._user_repository.exists_by_email(dto.email)
            if exists:
                raise DuplicateEntityException("Usuario", "email", dto.email)
            
            # 4. Crear usuario en Supabase Auth
            auth_result = await self._auth_service.sign_up(
                email=dto.email,
                password=dto.password,
                user_data={
                    'first_name': dto.first_name,
                    'last_name': dto.last_name,
                    'role': dto.role
                }
            )
            
            if not auth_result.success:
                return CreateUserResponse(
                    success=False,
                    error_message=auth_result.error_message or "Error al crear usuario en autenticación"
                )
            
            # 5. Crear usuario en nuestra base de datos
            user = User.create(
                email=dto.email,
                first_name=dto.first_name,
                last_name=dto.last_name,
                role=dto.role,
                phone=dto.phone
            )
            user.supabase_uid = auth_result.user_id
            
            created_user = await self._user_repository.create(user)
            
            # 6. Retornar respuesta
            return CreateUserResponse(
                success=True,
                user=UserResponseDTO.from_entity(created_user)
            )
            
        except DuplicateEntityException as e:
            return CreateUserResponse(
                success=False,
                error_message=str(e)
            )
        except AuthorizationException as e:
            return CreateUserResponse(
                success=False,
                error_message=str(e)
            )
        except Exception as e:
            return CreateUserResponse(
                success=False,
                error_message=Messages.ERROR_GENERIC
            )
