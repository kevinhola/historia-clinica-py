"""
Repositorios - Implementación de interfaces del dominio
"""

from .user_repository import UserRepository
from .patient_repository import PatientRepository
from .historia_repository import HistoriaRepository

__all__ = ['UserRepository', 'PatientRepository', 'HistoriaRepository']
