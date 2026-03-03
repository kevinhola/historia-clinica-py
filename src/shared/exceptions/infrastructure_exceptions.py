"""
Excepciones de la capa de infraestructura
"""

from typing import Optional


class InfrastructureException(Exception):
    """Excepción base de infraestructura"""
    
    def __init__(self, message: str, details: Optional[str] = None):
        super().__init__(message)
        self.message = message
        self.details = details
    
    def __str__(self) -> str:
        if self.details:
            return f"{self.message} - Detalles: {self.details}"
        return self.message


class DatabaseException(InfrastructureException):
    """Excepción de base de datos"""
    
    def __init__(self, message: str = "Error de base de datos", 
                 operation: Optional[str] = None, details: Optional[str] = None):
        super().__init__(message, details)
        self.operation = operation


class NetworkException(InfrastructureException):
    """Excepción de red"""
    
    def __init__(self, message: str = "Error de conexión", 
                 url: Optional[str] = None, details: Optional[str] = None):
        super().__init__(message, details)
        self.url = url


class ExternalServiceException(InfrastructureException):
    """Excepción de servicio externo"""
    
    def __init__(self, service_name: str, message: str, 
                 status_code: Optional[int] = None, details: Optional[str] = None):
        super().__init__(f"Error en {service_name}: {message}", details)
        self.service_name = service_name
        self.status_code = status_code


class ConfigurationException(InfrastructureException):
    """Excepción de configuración"""
    pass


class RepositoryException(InfrastructureException):
    """Excepción de repositorio"""
    pass
