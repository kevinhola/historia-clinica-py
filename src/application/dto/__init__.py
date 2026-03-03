"""
Data Transfer Objects (DTOs)
"""

from .user_dto import UserCreateDTO, UserUpdateDTO, UserResponseDTO
from .patient_dto import PatientCreateDTO, PatientUpdateDTO, PatientResponseDTO
from .historia_dto import HistoriaCreateDTO, HistoriaUpdateDTO, HistoriaResponseDTO
from .auth_dto import LoginDTO, AuthResponseDTO

__all__ = [
    'UserCreateDTO',
    'UserUpdateDTO', 
    'UserResponseDTO',
    'PatientCreateDTO',
    'PatientUpdateDTO',
    'PatientResponseDTO',
    'HistoriaCreateDTO',
    'HistoriaUpdateDTO',
    'HistoriaResponseDTO',
    'LoginDTO',
    'AuthResponseDTO',
]
