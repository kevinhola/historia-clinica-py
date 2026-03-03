"""
Caso de uso: Login
"""

from dataclasses import dataclass
from typing import Optional

from ....domain.interfaces.auth_service import IAuthService
from ....domain.interfaces.user_repository import IUserRepository
from ....core.dependency_container import get_container
from ....core.constants import Messages
from ...dto.auth_dto import LoginDTO, AuthResponseDTO
from ....shared.exceptions.application_exceptions import AuthenticationException


@dataclass
class LoginRequest:
    """Request del caso de uso"""
    email: str
    password: str
    remember_me: bool = False


@dataclass
class LoginResponse:
    """Response del caso de uso"""
    success: bool
    auth_data: Optional[AuthResponseDTO] = None
    error_message: Optional[str] = None


class LoginUseCase:
    """
    Caso de uso para iniciar sesión.
    Orquesta la autenticación con Supabase y carga datos del usuario.
    """
    
    def __init__(
        self,
        auth_service: Optional[IAuthService] = None,
        user_repository: Optional[IUserRepository] = None
    ):
        container = get_container()
        self._auth_service = auth_service or container.resolve(IAuthService)
        self._user_repository = user_repository or container.resolve(IUserRepository)
    
    async def execute(self, request: LoginRequest) -> LoginResponse:
        """
        Ejecuta el caso de uso
        
        Args:
            request: Datos de login
            
        Returns:
            Resultado del login
        """
        try:
            # 1. Validar request
            dto = LoginDTO(
                email=request.email.lower().strip(),
                password=request.password,
                remember_me=request.remember_me
            )
            
            validation_errors = dto.validate()
            if validation_errors:
                return LoginResponse(
                    success=False,
                    error_message="; ".join(validation_errors)
                )
            
            # 2. Autenticar con Supabase
            auth_result = await self._auth_service.sign_in(
                dto.email, 
                dto.password
            )
            
            if not auth_result.success:
                return LoginResponse(
                    success=False,
                    error_message=auth_result.error_message or Messages.AUTH_LOGIN_ERROR
                )
            
            # 3. Cargar datos del usuario desde la base de datos
            user = await self._user_repository.get_by_supabase_uid(
                auth_result.user_id
            )
            
            if not user:
                # Cerrar sesión en Supabase si el usuario no existe en nuestra BD
                await self._auth_service.sign_out()
                return LoginResponse(
                    success=False,
                    error_message="Usuario no encontrado en el sistema"
                )
            
            if not user.is_active:
                await self._auth_service.sign_out()
                return LoginResponse(
                    success=False,
                    error_message="Usuario desactivado. Contacte al administrador."
                )
            
            # 4. Actualizar último login
            user.update_last_login()
            await self._user_repository.update(user)
            
            # 5. Construir respuesta
            auth_dto = AuthResponseDTO(
                success=True,
                user_id=str(user.id),
                email=user.email,
                access_token=auth_result.access_token,
                refresh_token=auth_result.refresh_token,
                expires_at=auth_result.expires_at.isoformat() if auth_result.expires_at else None,
                role=user.role,
                first_name=user.first_name,
                last_name=user.last_name,
                full_name=user.full_name
            )
            
            return LoginResponse(
                success=True,
                auth_data=auth_dto
            )
            
        except Exception as e:
            # Loggear error
            return LoginResponse(
                success=False,
                error_message=Messages.ERROR_GENERIC
            )
    
    async def execute_simple(self, email: str, password: str) -> LoginResponse:
        """Versión simplificada para uso directo"""
        return await self.execute(LoginRequest(email=email, password=password))
