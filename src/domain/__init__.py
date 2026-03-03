"""
Domain layer - Entidades y lógica de negocio
"""

from .entities.user import User
from .entities.patient import Patient
from .entities.historia_clinica import HistoriaClinica
from .value_objects.email import Email
from .value_objects.phone import Phone
from .value_objects.document import Document

__all__ = [
    'User',
    'Patient', 
    'HistoriaClinica',
    'Email',
    'Phone',
    'Document'
]
