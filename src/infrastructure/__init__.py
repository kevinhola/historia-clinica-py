"""
Infrastructure layer - Implementación de interfaces del dominio
"""

from .supabase.supabase_client import SupabaseClient
from .auth.supabase_auth_service import SupabaseAuthService
from .repositories.user_repository import UserRepository
from .repositories.patient_repository import PatientRepository
from .repositories.historia_repository import HistoriaRepository

__all__ = [
    'SupabaseClient',
    'SupabaseAuthService',
    'UserRepository',
    'PatientRepository',
    'HistoriaRepository',
]
