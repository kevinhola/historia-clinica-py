"""
Core module - Configuración central del sistema
"""

from .config import Config
from .constants import AppConstants, UserRole, Messages
from .dependency_container import DependencyContainer

__all__ = ['Config', 'AppConstants', 'UserRole', 'Messages', 'DependencyContainer']
