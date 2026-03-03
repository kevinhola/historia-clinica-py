"""
Sistema de logging estructurado
"""

import logging
import sys
from pathlib import Path
from typing import Optional

from .config import get_config


def get_logger(name: str) -> logging.Logger:
    """
    Obtiene un logger configurado
    
    Args:
        name: Nombre del logger (normalmente __name__)
        
    Returns:
        Logger configurado
    """
    return logging.getLogger(name)


def setup_logging():
    """Configura el sistema de logging"""
    config = get_config()
    
    # Nivel de logging
    level = getattr(logging, config.LOG_LEVEL.upper(), logging.INFO)
    
    # Formato
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Logger raíz
    root_logger = logging.getLogger()
    root_logger.setLevel(level)
    
    # Limpiar handlers existentes
    root_logger.handlers.clear()
    
    # Handler para consola
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)
    
    # Handler para archivo (si está configurado)
    if config.LOG_FILE:
        try:
            log_path = Path(config.LOG_FILE)
            log_path.parent.mkdir(parents=True, exist_ok=True)
            
            file_handler = logging.FileHandler(log_path, encoding='utf-8')
            file_handler.setLevel(level)
            file_handler.setFormatter(formatter)
            root_logger.addHandler(file_handler)
        except Exception as e:
            print(f"No se pudo configurar logging en archivo: {e}")
    
    # Reducir logging de librerías externas
    logging.getLogger('urllib3').setLevel(logging.WARNING)
    logging.getLogger('supabase').setLevel(logging.WARNING)
