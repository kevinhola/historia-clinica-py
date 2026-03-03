"""
MedCore - Sistema de Historias Clínicas
Punto de entrada principal de la aplicación
"""

import sys
import asyncio
from pathlib import Path

# Agregar src al path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from src.core.config import get_config
from src.core.logging import setup_logging, get_logger
from src.core.dependency_container import get_container
from src.domain.interfaces import (
    IUserRepository, IPatientRepository, 
    IHistoriaRepository, IAuthService
)
from src.infrastructure import (
    SupabaseAuthService, UserRepository,
    PatientRepository, HistoriaRepository
)
from src.presentation.main_window import MainWindow
from src.presentation.styles.style_manager import get_style_manager

logger = get_logger(__name__)


def register_dependencies():
    """Registra todas las dependencias en el contenedor"""
    container = get_container()
    
    # Servicios
    container.register(IAuthService, SupabaseAuthService())
    
    # Repositorios
    container.register(IUserRepository, UserRepository())
    container.register(IPatientRepository, PatientRepository())
    container.register(IHistoriaRepository, HistoriaRepository())
    
    logger.info("Dependencias registradas correctamente")


def setup_application():
    """Configura la aplicación Qt"""
    # Configurar atributos de la aplicación
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )
    
    # Crear aplicación
    app = QApplication(sys.argv)
    
    # Configurar fuente por defecto
    font = QFont("Segoe UI", 10)
    font.setStyleHint(QFont.SansSerif)
    app.setFont(font)
    
    # Configurar información de la aplicación
    config = get_config()
    app.setApplicationName(config.APP_NAME)
    app.setApplicationVersion(config.APP_VERSION)
    app.setOrganizationName(config.APP_ORGANIZATION)
    
    return app


def main():
    """Función principal"""
    try:
        # Configurar logging
        setup_logging()
        logger.info(f"Iniciando {get_config().APP_NAME} v{get_config().APP_VERSION}")
        
        # Registrar dependencias
        register_dependencies()
        
        # Configurar aplicación Qt
        app = setup_application()
        
        # Aplicar tema
        get_style_manager().apply_theme()
        
        # Crear y mostrar ventana principal
        window = MainWindow()
        window.show()
        
        logger.info("Aplicación iniciada correctamente")
        
        # Ejecutar loop de eventos
        sys.exit(app.exec())
        
    except Exception as e:
        logger.error(f"Error fatal al iniciar la aplicación: {e}")
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
