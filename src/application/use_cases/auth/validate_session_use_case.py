"""
Caso de uso: Validar Sesión
"""

from typing import Optional
from datetime import datetime

from ....domain.interfaces.auth_service import IAuthService
from ....core.dependency_container import get_container
from ...dto.auth_dto import SessionDTO


class ValidateSessionUseCase:
    """
    Caso de uso para validar la sesión actual.
    """
    
    def __init__(self, auth_service: Optional[IAuthService] = None):
        container = get_container()
        self._auth_service = auth_service or container.resolve(IAuthService)
    
    async def execute(self) -> SessionDTO:
        """
        Valida la sesión actual
        
        Returns:
            Información de la sesión
        """
        try:
            session_info = await self._auth_service.get_session()
            
            return SessionDTO(
                is_valid=session_info.is_valid,
                user_id=session_info.user_id,
                email=session_info.email,
                role=session_info.role,
                expires_at=session_info.expires_at.isoformat() if session_info.expires_at else None
            )
        except Exception:
            return SessionDTO(is_valid=False)
    
    def is_authenticated(self) -> bool:
        """Verifica si hay sesión activa (síncrono)"""
        return self._auth_service.is_authenticated()
    
    async def refresh_if_needed(self) -> bool:
        """
        Refresca la sesión si está próxima a expirar
        
        Returns:
            True si la sesión es válida (refrescada o no)
        """
        try:
            session = await self._auth_service.get_session()
            
            if not session.is_valid:
                return False
            
            # Si expira en menos de 5 minutos, refrescar
            if session.expires_at:
                time_to_expire = (session.expires_at - datetime.now()).total_seconds()
                if time_to_expire < 300:  # 5 minutos
                    result = await self._auth_service.refresh_session()
                    return result.success
            
            return True
        except Exception:
            return False
