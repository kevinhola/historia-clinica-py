"""
Cliente simplificado de Supabase sin dependencias problemáticas
Usa httpx directamente
"""

import json
from typing import Optional, Dict, Any, List
from datetime import datetime
import httpx

from ...core.config import get_config
from ...core.logging import get_logger

logger = get_logger(__name__)


class SimpleSupabaseClient:
    """
    Cliente simplificado de Supabase usando httpx.
    No requiere la librería oficial de Supabase.
    """
    
    _instance: Optional['SimpleSupabaseClient'] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        config = get_config()
        self.base_url = config.SUPABASE_URL
        self.api_key = config.SUPABASE_KEY
        self._client = httpx.AsyncClient(
            base_url=f"{self.base_url}/rest/v1",
            headers={
                "apikey": self.api_key,
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "Prefer": "return=representation"
            }
        )
        self._initialized = True
        logger.info("SimpleSupabaseClient inicializado")
    
    async def select(
        self,
        table: str,
        columns: str = "*",
        filters: Optional[Dict[str, Any]] = None,
        order_by: Optional[str] = None,
        ascending: bool = True,
        limit: Optional[int] = None,
        offset: Optional[int] = None
    ) -> List[Dict]:
        """Realiza una consulta SELECT"""
        params = {"select": columns}
        
        if filters:
            for key, value in filters.items():
                params[key] = f"eq.{value}"
        
        if order_by:
            direction = "asc" if ascending else "desc"
            params["order"] = f"{order_by}.{direction}"
        
        if limit:
            params["limit"] = limit
        
        if offset:
            params["offset"] = offset
        
        try:
            response = await self._client.get(f"/{table}", params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error en select {table}: {e}")
            return []
    
    async def insert(self, table: str, data: Dict[str, Any]) -> Dict:
        """Inserta un registro"""
        # Agregar timestamps
        if "created_at" not in data:
            data["created_at"] = datetime.now().isoformat()
        if "updated_at" not in data:
            data["updated_at"] = datetime.now().isoformat()
        
        try:
            response = await self._client.post(f"/{table}", json=data)
            response.raise_for_status()
            result = response.json()
            return result[0] if isinstance(result, list) else result
        except Exception as e:
            logger.error(f"Error en insert {table}: {e}")
            raise
    
    async def update(
        self,
        table: str,
        data: Dict[str, Any],
        filters: Dict[str, Any]
    ) -> Dict:
        """Actualiza registros"""
        data["updated_at"] = datetime.now().isoformat()
        
        params = {}
        for key, value in filters.items():
            params[key] = f"eq.{value}"
        
        try:
            response = await self._client.patch(f"/{table}", json=data, params=params)
            response.raise_for_status()
            result = response.json()
            return result[0] if isinstance(result, list) else result
        except Exception as e:
            logger.error(f"Error en update {table}: {e}")
            raise
    
    async def delete(self, table: str, filters: Dict[str, Any]) -> bool:
        """Elimina registros"""
        params = {}
        for key, value in filters.items():
            params[key] = f"eq.{value}"
        
        try:
            response = await self._client.delete(f"/{table}", params=params)
            response.raise_for_status()
            return True
        except Exception as e:
            logger.error(f"Error en delete {table}: {e}")
            return False


# Cliente de autenticación simplificado
class SimpleAuthClient:
    """Cliente de autenticación simplificado"""
    
    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url
        self.api_key = api_key
        self._client = httpx.AsyncClient(
            base_url=f"{base_url}/auth/v1",
            headers={
                "apikey": api_key,
                "Content-Type": "application/json"
            }
        )
        self._current_session: Optional[Dict] = None
    
    async def sign_in_with_password(self, email: str, password: str) -> Dict:
        """Inicia sesión"""
        try:
            response = await self._client.post(
                "/token?grant_type=password",
                json={"email": email, "password": password}
            )
            response.raise_for_status()
            data = response.json()
            
            self._current_session = {
                "access_token": data.get("access_token"),
                "refresh_token": data.get("refresh_token"),
                "user": data.get("user", {})
            }
            
            return {
                "user": data.get("user", {}),
                "session": {
                    "access_token": data.get("access_token"),
                    "refresh_token": data.get("refresh_token"),
                    "expires_at": data.get("expires_at")
                }
            }
        except Exception as e:
            logger.error(f"Error en sign_in: {e}")
            raise
    
    async def sign_up(self, email: str, password: str, user_data: Dict = None) -> Dict:
        """Registra un usuario"""
        payload = {"email": email, "password": password}
        if user_data:
            payload["data"] = user_data
        
        try:
            response = await self._client.post("/signup", json=payload)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error en sign_up: {e}")
            raise
    
    async def sign_out(self) -> bool:
        """Cierra sesión"""
        self._current_session = None
        return True
    
    def get_session(self) -> Optional[Dict]:
        """Obtiene la sesión actual"""
        return self._current_session


def get_simple_supabase_client() -> SimpleSupabaseClient:
    """Obtiene el cliente simplificado"""
    return SimpleSupabaseClient()
