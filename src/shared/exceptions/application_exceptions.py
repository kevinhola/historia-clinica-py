"""
Excepciones de la capa de aplicación
"""

from typing import Optional


class ApplicationException(Exception):
    """Excepción base de la capa de aplicación"""
    
    def __init__(self, message: str, inner_exception: Optional[Exception] = None):
        super().__init__(message)
        self.message = message
        self.inner_exception = inner_exception
    
    def __str__(self) -> str:
        if self.inner_exception:
            return f"{self.message} (Causa: {self.inner_exception})"
        return self.message


class AuthenticationException(ApplicationException):
    """Excepción de autenticación"""
    
    def __init__(self, message: str = "Autenticación fallida"):
        super().__init__(message)


class AuthorizationException(ApplicationException):
    """Excepción de autorización (permisos)"""
    
    def __init__(self, message: str = "No tiene permisos para realizar esta acción"):
        super().__init__(message)


class UseCaseException(ApplicationException):
    """Excepción en caso de uso"""
    pass


class SessionExpiredException(ApplicationException):
    """Excepción cuando la sesión ha expirado"""
    
    def __init__(self, message: str = "Su sesión ha expirado"):
        super().__init__(message)


class InvalidOperationException(ApplicationException):
    """Excepción cuando se intenta una operación inválida"""
    pass
