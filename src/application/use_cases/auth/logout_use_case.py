"""
Caso de uso: Logout
"""

from typing import Optional

from ....domain.interfaces.auth_service import IAuthService
from ....core.dependency_container import get_container
from ....core.constants import Messages


class LogoutUseCase:
    """
    Caso de uso para cerrar sesión.
    """
    
    def __init__(self, auth_service: Optional[IAuthService] = None):
        container = get_container()
        self._auth_service = auth_service or container.resolve(IAuthService)
    
    async def execute(self) -> bool:
        """
        Ejecuta el cierre de sesión
        
        Returns:
            True si se cerró correctamente
        """
        try:
            return await self._auth_service.sign_out()
        except Exception:
            return False
    
    async def execute_with_message(self) -> str:
        """
        Ejecuta el cierre de sesión retornando mensaje
        
        Returns:
            Mensaje de resultado
        """
        success = await self.execute()
        return Messages.AUTH_LOGOUT_SUCCESS if success else Messages.ERROR_GENERIC
