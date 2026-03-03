"""
Value Objects - Objetos de valor inmutables del dominio
"""

from .email import Email
from .phone import Phone
from .document import Document

__all__ = ['Email', 'Phone', 'Document']
