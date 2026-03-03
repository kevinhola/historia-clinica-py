"""
Interfaces del dominio - Contratos para repositorios y servicios
"""

from .user_repository import IUserRepository
from .patient_repository import IPatientRepository
from .historia_repository import IHistoriaRepository
from .auth_service import IAuthService

__all__ = [
    'IUserRepository',
    'IPatientRepository', 
    'IHistoriaRepository',
    'IAuthService'
]
