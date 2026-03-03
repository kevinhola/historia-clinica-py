"""
Configuración central del sistema
Gestiona variables de entorno y configuración global
"""

import os
from dataclasses import dataclass
from typing import Optional
from pathlib import Path


@dataclass(frozen=True)
class Config:
    """
    Configuración inmutable del sistema.
    Utiliza variables de entorno con valores por defecto.
    """
    # Supabase Configuration
    SUPABASE_URL: str = "https://xepkiubtsmnrlbhqcrwu.supabase.co"
    SUPABASE_KEY: str = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InhlcGtpdWJ0c21ucmxiaHFjcnd1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzA0OTg1NTYsImV4cCI6MjA4NjA3NDU1Nn0.CvptBz13RKildmqSqR_5rYkBGeOLJYuyCm6IGAFO42k"
    
    # Application Settings
    APP_NAME: str = "MedCore - Historias Clínicas"
    APP_VERSION: str = "1.0.0"
    APP_ORGANIZATION: str = "MedCore Systems"
    
    # UI Settings
    WINDOW_MIN_WIDTH: int = 1200
    WINDOW_MIN_HEIGHT: int = 700
    SIDEBAR_WIDTH: int = 260
    SIDEBAR_COLLAPSED_WIDTH: int = 70
    
    # Theme Settings
    THEME_PRIMARY_COLOR: str = "#3B82F6"
    THEME_SECONDARY_COLOR: str = "#10B981"
    THEME_DANGER_COLOR: str = "#EF4444"
    THEME_WARNING_COLOR: str = "#F59E0B"
    THEME_BACKGROUND_DARK: str = "#0F172A"
    THEME_SURFACE_DARK: str = "#1E293B"
    THEME_TEXT_PRIMARY: str = "#F8FAFC"
    THEME_TEXT_SECONDARY: str = "#94A3B8"
    
    # Session Settings
    SESSION_TIMEOUT_MINUTES: int = 30
    TOKEN_REFRESH_MARGIN: int = 300  # 5 minutos antes de expirar
    
    # Export Settings
    PDF_EXPORT_PATH: str = "exports/pdf"
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/medcore.log"
    
    @classmethod
    def from_env(cls) -> 'Config':
        """Carga configuración desde variables de entorno"""
        return cls(
            SUPABASE_URL=os.getenv('SUPABASE_URL', cls.SUPABASE_URL),
            SUPABASE_KEY=os.getenv('SUPABASE_KEY', cls.SUPABASE_KEY),
            APP_NAME=os.getenv('APP_NAME', cls.APP_NAME),
            APP_VERSION=os.getenv('APP_VERSION', cls.APP_VERSION),
            LOG_LEVEL=os.getenv('LOG_LEVEL', cls.LOG_LEVEL),
        )
    
    @property
    def is_development(self) -> bool:
        """Verifica si está en modo desarrollo"""
        return os.getenv('ENVIRONMENT', 'production').lower() == 'development'
    
    @property
    def exports_dir(self) -> Path:
        """Directorio de exportaciones"""
        path = Path(self.PDF_EXPORT_PATH)
        path.mkdir(parents=True, exist_ok=True)
        return path
    
    @property
    def logs_dir(self) -> Path:
        """Directorio de logs"""
        path = Path(self.LOG_FILE).parent
        path.mkdir(parents=True, exist_ok=True)
        return path


# Instancia global de configuración
_config_instance: Optional[Config] = None


def get_config() -> Config:
    """Obtiene instancia singleton de configuración"""
    global _config_instance
    if _config_instance is None:
        _config_instance = Config.from_env()
    return _config_instance


def reset_config():
    """Resetea la configuración (útil para tests)"""
    global _config_instance
    _config_instance = None
