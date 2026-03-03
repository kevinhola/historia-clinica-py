"""
Vista de login
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QPushButton, QFrame, QMessageBox
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont
import asyncio

from ....core.config import get_config
from ....core.constants import Messages
from ....core.dependency_container import get_container
from ....core.logging import get_logger
from ....application.use_cases.auth.login_use_case import LoginUseCase
from ...styles.style_manager import get_style_manager
from ...components.loading_spinner import LoadingSpinner

logger = get_logger(__name__)


class LoginView(QWidget):
    """Vista de inicio de sesión"""
    
    login_success = Signal(dict)  # Emite datos del usuario
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self._login_use_case = LoginUseCase()
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la UI"""
        self.setObjectName("login-view")
        
        # Layout principal centrado
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        
        # Card de login
        self.card = QFrame()
        self.card.setObjectName("login-card")
        self.card.setFixedWidth(420)
        
        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(40, 40, 40, 40)
        card_layout.setSpacing(20)
        
        # Logo
        self.logo = QLabel("🏥")
        self.logo.setAlignment(Qt.AlignCenter)
        font = QFont("Segoe UI", 48)
        self.logo.setFont(font)
        card_layout.addWidget(self.logo)
        
        # Título
        self.title = QLabel(get_config().APP_NAME)
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setObjectName("title")
        font = QFont("Segoe UI", 24)
        font.setBold(True)
        self.title.setFont(font)
        card_layout.addWidget(self.title)
        
        # Subtítulo
        self.subtitle = QLabel("Sistema de Historias Clínicas")
        self.subtitle.setAlignment(Qt.AlignCenter)
        self.subtitle.setObjectName("subtitle")
        font = QFont("Segoe UI", 14)
        self.subtitle.setFont(font)
        card_layout.addWidget(self.subtitle)
        
        card_layout.addSpacing(20)
        
        # Email
        self.email_label = QLabel("Correo electrónico")
        self.email_label.setObjectName("field-label")
        card_layout.addWidget(self.email_label)
        
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("usuario@ejemplo.com")
        self.email_input.setFixedHeight(44)
        self.email_input.returnPressed.connect(self.on_login)
        card_layout.addWidget(self.email_input)
        
        # Contraseña
        self.password_label = QLabel("Contraseña")
        self.password_label.setObjectName("field-label")
        card_layout.addWidget(self.password_label)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("••••••••")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setFixedHeight(44)
        self.password_input.returnPressed.connect(self.on_login)
        card_layout.addWidget(self.password_input)
        
        # Error
        self.error_label = QLabel("")
        self.error_label.setObjectName("error-label")
        self.error_label.setAlignment(Qt.AlignCenter)
        self.error_label.setWordWrap(True)
        self.error_label.setVisible(False)
        card_layout.addWidget(self.error_label)
        
        card_layout.addSpacing(10)
        
        # Botón de login
        self.login_btn = QPushButton("Iniciar Sesión")
        self.login_btn.setFixedHeight(48)
        self.login_btn.setCursor(Qt.PointingHandCursor)
        self.login_btn.clicked.connect(self.on_login)
        font = QFont("Segoe UI", 14)
        font.setBold(True)
        self.login_btn.setFont(font)
        card_layout.addWidget(self.login_btn)
        
        # Loading spinner
        self.spinner = LoadingSpinner("Verificando...")
        self.spinner.setVisible(False)
        card_layout.addWidget(self.spinner)
        
        card_layout.addStretch()
        
        # Versión
        self.version_label = QLabel(f"v{get_config().APP_VERSION}")
        self.version_label.setAlignment(Qt.AlignCenter)
        self.version_label.setObjectName("version")
        card_layout.addWidget(self.version_label)
        
        layout.addWidget(self.card)
        
        # Estilos
        self.update_style()
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            #login-view {{
                background-color: {theme.background};
            }}
            #login-card {{
                background-color: {theme.surface};
                border: 1px solid {theme.border};
                border-radius: 16px;
            }}
            #title {{
                color: {theme.text_primary};
                background: transparent;
            }}
            #subtitle {{
                color: {theme.text_secondary};
                background: transparent;
            }}
            #field-label {{
                color: {theme.text_secondary};
                font-size: 13px;
                font-weight: 500;
                background: transparent;
            }}
            #error-label {{
                color: {theme.danger};
                font-size: 13px;
                background: transparent;
                padding: 8px;
            }}
            #version {{
                color: {theme.text_muted};
                font-size: 12px;
                background: transparent;
            }}
            QLineEdit {{
                background-color: {theme.input_bg};
                border: 1px solid {theme.input_border};
                border-radius: 8px;
                padding: 0 16px;
                color: {theme.text_primary};
                font-size: 14px;
            }}
            QLineEdit:focus {{
                border: 2px solid {theme.primary};
            }}
            QPushButton {{
                background-color: {theme.primary};
                color: {theme.text_on_primary};
                border: none;
                border-radius: 8px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {theme.primary_hover};
            }}
            QPushButton:disabled {{
                background-color: {theme.surface_light};
                color: {theme.text_muted};
            }}
        """)
    
    def on_login(self):
        """Maneja el click en login"""
        email = self.email_input.text().strip()
        password = self.password_input.text()
        
        # Validar
        if not email:
            self.show_error("Ingrese su correo electrónico")
            return
        
        if not password:
            self.show_error("Ingrese su contraseña")
            return
        
        # Ocultar error
        self.error_label.setVisible(False)
        
        # Mostrar loading
        self.set_loading(True)
        
        # Ejecutar login
        try:
            response = asyncio.run(
                self._login_use_case.execute_simple(email, password)
            )
            
            if response.success and response.auth_data:
                self.login_success.emit(response.auth_data.__dict__)
            else:
                self.show_error(response.error_message or Messages.AUTH_LOGIN_ERROR)
        
        except Exception as e:
            logger.error(f"Error en login: {e}")
            self.show_error(Messages.ERROR_GENERIC)
        
        finally:
            self.set_loading(False)
    
    def show_error(self, message: str):
        """Muestra mensaje de error"""
        self.error_label.setText(message)
        self.error_label.setVisible(True)
    
    def set_loading(self, loading: bool):
        """Establece estado de carga"""
        self.login_btn.setVisible(not loading)
        self.spinner.setVisible(loading)
        
        if loading:
            self.spinner.start()
        else:
            self.spinner.stop()
        
        self.email_input.setEnabled(not loading)
        self.password_input.setEnabled(not loading)
    
    def clear(self):
        """Limpia el formulario"""
        self.email_input.clear()
        self.password_input.clear()
        self.error_label.setVisible(False)
