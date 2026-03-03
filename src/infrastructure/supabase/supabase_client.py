"""
Cliente de Supabase - Singleton para conexión con Supabase
"""

from typing import Optional, Dict, Any, List
import asyncio
from datetime import datetime

try:
    from supabase import create_client, Client
    from postgrest import APIError
except ImportError:
    Client = None
    create_client = None
    APIError = Exception

from ...core.config import get_config
from ...core.logging import get_logger
from ...shared.exceptions.infrastructure_exceptions import (
    DatabaseException, NetworkException, ConfigurationException
)

logger = get_logger(__name__)


class SupabaseClient:
    """
    Cliente singleton para interactuar con Supabase.
    Maneja la conexión y operaciones con la base de datos.
    """
    
    _instance: Optional['SupabaseClient'] = None
    _client: Optional[Client] = None
    _lock = asyncio.Lock()
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if self._client is None:
            self._initialize()
    
    def _initialize(self) -> None:
        """Inicializa el cliente de Supabase"""
        config = get_config()
        
        if not create_client:
            raise ConfigurationException(
                "Supabase no está instalado. Ejecute: pip install supabase"
            )
        
        if config.SUPABASE_URL == "https://your-project.supabase.co":
            logger.warning("Supabase URL no configurada. Usando valores por defecto.")
        
        try:
            self._client = create_client(
                config.SUPABASE_URL,
                config.SUPABASE_KEY
            )
            logger.info("Cliente Supabase inicializado correctamente")
        except Exception as e:
            logger.error(f"Error al inicializar Supabase: {e}")
            raise ConfigurationException(
                "No se pudo inicializar el cliente de Supabase",
                details=str(e)
            )
    
    @property
    def client(self) -> Client:
        """Obtiene el cliente de Supabase"""
        if self._client is None:
            self._initialize()
        return self._client
    
    @property
    def auth(self):
        """Obtiene el servicio de autenticación"""
        return self.client.auth
    
    def table(self, table_name: str):
        """Obtiene referencia a una tabla"""
        return self.client.table(table_name)
    
    # Métodos CRUD genéricos
    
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
        """
        Realiza una consulta SELECT
        
        Args:
            table: Nombre de la tabla
            columns: Columnas a seleccionar
            filters: Filtros where
            order_by: Campo para ordenar
            ascending: Dirección del orden
            limit: Límite de resultados
            offset: Offset para paginación
            
        Returns:
            Lista de registros
        """
        try:
            query = self.table(table).select(columns)
            
            # Aplicar filtros
            if filters:
                for key, value in filters.items():
                    if isinstance(value, tuple) and len(value) == 2:
                        # Operador personalizado ("gt", 5) -> greater than
                        op, val = value
                        query = query.filter(key, op, val)
                    else:
                        query = query.eq(key, value)
            
            # Ordenar
            if order_by:
                if ascending:
                    query = query.order(order_by, desc=False)
                else:
                    query = query.order(order_by, desc=True)
            
            # Paginación
            if limit:
                query = query.limit(limit)
            if offset:
                query = query.range(offset, offset + limit - 1)
            
            response = await asyncio.to_thread(query.execute)
            return response.data or []
            
        except APIError as e:
            logger.error(f"Error en SELECT {table}: {e}")
            raise DatabaseException(
                f"Error al consultar {table}",
                operation="SELECT",
                details=str(e)
            )
        except Exception as e:
            logger.error(f"Error inesperado en SELECT {table}: {e}")
            raise NetworkException(
                "Error de conexión",
                details=str(e)
            )
    
    async def insert(
        self,
        table: str,
        data: Dict[str, Any]
    ) -> Dict:
        """
        Inserta un registro
        
        Args:
            table: Nombre de la tabla
            data: Datos a insertar
            
        Returns:
            Registro insertado
        """
        try:
            # Agregar timestamps
            if 'created_at' not in data:
                data['created_at'] = datetime.now().isoformat()
            if 'updated_at' not in data:
                data['updated_at'] = datetime.now().isoformat()
            
            response = await asyncio.to_thread(
                self.table(table).insert(data).execute
            )
            
            if response.data:
                return response.data[0]
            return data
            
        except APIError as e:
            logger.error(f"Error en INSERT {table}: {e}")
            raise DatabaseException(
                f"Error al insertar en {table}",
                operation="INSERT",
                details=str(e)
            )
        except Exception as e:
            logger.error(f"Error inesperado en INSERT {table}: {e}")
            raise NetworkException(
                "Error de conexión",
                details=str(e)
            )
    
    async def update(
        self,
        table: str,
        data: Dict[str, Any],
        filters: Dict[str, Any]
    ) -> Dict:
        """
        Actualiza registros
        
        Args:
            table: Nombre de la tabla
            data: Datos a actualizar
            filters: Filtros where
            
        Returns:
            Registro actualizado
        """
        try:
            # Agregar timestamp de actualización
            data['updated_at'] = datetime.now().isoformat()
            
            query = self.table(table).update(data)
            
            # Aplicar filtros
            for key, value in filters.items():
                query = query.eq(key, value)
            
            response = await asyncio.to_thread(query.execute)
            
            if response.data:
                return response.data[0]
            return data
            
        except APIError as e:
            logger.error(f"Error en UPDATE {table}: {e}")
            raise DatabaseException(
                f"Error al actualizar {table}",
                operation="UPDATE",
                details=str(e)
            )
        except Exception as e:
            logger.error(f"Error inesperado en UPDATE {table}: {e}")
            raise NetworkException(
                "Error de conexión",
                details=str(e)
            )
    
    async def delete(
        self,
        table: str,
        filters: Dict[str, Any]
    ) -> bool:
        """
        Elimina registros (soft delete recomendado)
        
        Args:
            table: Nombre de la tabla
            filters: Filtros where
            
        Returns:
            True si se eliminó correctamente
        """
        try:
            query = self.table(table).delete()
            
            # Aplicar filtros
            for key, value in filters.items():
                query = query.eq(key, value)
            
            await asyncio.to_thread(query.execute)
            return True
            
        except APIError as e:
            logger.error(f"Error en DELETE {table}: {e}")
            raise DatabaseException(
                f"Error al eliminar de {table}",
                operation="DELETE",
                details=str(e)
            )
        except Exception as e:
            logger.error(f"Error inesperado en DELETE {table}: {e}")
            raise NetworkException(
                "Error de conexión",
                details=str(e)
            )
    
    async def count(
        self,
        table: str,
        filters: Optional[Dict[str, Any]] = None
    ) -> int:
        """
        Cuenta registros
        
        Args:
            table: Nombre de la tabla
            filters: Filtros where
            
        Returns:
            Cantidad de registros
        """
        try:
            # Usar una consulta con count
            query = self.client.from_(table).select("*", count="exact")
            
            if filters:
                for key, value in filters.items():
                    query = query.eq(key, value)
            
            response = await asyncio.to_thread(query.execute)
            return response.count or 0
            
        except Exception as e:
            logger.error(f"Error en COUNT {table}: {e}")
            return 0
    
    # Método para ejecutar RPC (stored procedures)
    async def rpc(
        self,
        function_name: str,
        params: Optional[Dict[str, Any]] = None
    ) -> Any:
        """
        Ejecuta una función RPC (stored procedure)
        
        Args:
            function_name: Nombre de la función
            params: Parámetros de la función
            
        Returns:
            Resultado de la función
        """
        try:
            response = await asyncio.to_thread(
                self.client.rpc(function_name, params or {}).execute
            )
            return response.data
        except Exception as e:
            logger.error(f"Error en RPC {function_name}: {e}")
            raise DatabaseException(
                f"Error al ejecutar {function_name}",
                details=str(e)
            )


# Función helper para obtener el cliente
def get_supabase_client() -> SupabaseClient:
    """Obtiene la instancia singleton del cliente de Supabase"""
    return SupabaseClient()
