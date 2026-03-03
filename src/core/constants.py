"""
Constantes globales del sistema
"""

from enum import Enum, auto
from typing import Dict, List


class UserRole(Enum):
    """Roles de usuario del sistema"""
    ADMINISTRADOR = "administrador"
    MEDICO = "medico"
    RECEPCIONISTA = "recepcionista"
    
    @classmethod
    def get_all_roles(cls) -> List[str]:
        """Retorna todos los roles disponibles"""
        return [role.value for role in cls]
    
    @classmethod
    def get_display_name(cls, role_value: str) -> str:
        """Retorna nombre legible del rol"""
        display_names = {
            cls.ADMINISTRADOR.value: "Administrador",
            cls.MEDICO.value: "Médico",
            cls.RECEPCIONISTA.value: "Recepcionista"
        }
        return display_names.get(role_value, role_value.title())


class Permission(Enum):
    """Permisos del sistema"""
    # Usuarios
    USERS_CREATE = "users:create"
    USERS_READ = "users:read"
    USERS_UPDATE = "users:update"
    USERS_DELETE = "users:delete"
    
    # Pacientes
    PATIENTS_CREATE = "patients:create"
    PATIENTS_READ = "patients:read"
    PATIENTS_UPDATE = "patients:update"
    PATIENTS_DELETE = "patients:delete"
    
    # Historias Clínicas
    HISTORIES_CREATE = "histories:create"
    HISTORIES_READ = "histories:read"
    HISTORIES_UPDATE = "histories:update"
    HISTORIES_DELETE = "histories:delete"
    
    # Exportación
    EXPORT_PDF = "export:pdf"
    
    # Configuración
    SETTINGS_READ = "settings:read"
    SETTINGS_UPDATE = "settings:update"


class AppConstants:
    """Constantes de la aplicación"""
    
    # Permisos por rol
    ROLE_PERMISSIONS: Dict[str, List[str]] = {
        UserRole.ADMINISTRADOR.value: [
            # Todos los permisos
            Permission.USERS_CREATE.value,
            Permission.USERS_READ.value,
            Permission.USERS_UPDATE.value,
            Permission.USERS_DELETE.value,
            Permission.PATIENTS_CREATE.value,
            Permission.PATIENTS_READ.value,
            Permission.PATIENTS_UPDATE.value,
            Permission.PATIENTS_DELETE.value,
            Permission.HISTORIES_CREATE.value,
            Permission.HISTORIES_READ.value,
            Permission.HISTORIES_UPDATE.value,
            Permission.HISTORIES_DELETE.value,
            Permission.EXPORT_PDF.value,
            Permission.SETTINGS_READ.value,
            Permission.SETTINGS_UPDATE.value,
        ],
        UserRole.MEDICO.value: [
            # Gestión médica completa
            Permission.PATIENTS_CREATE.value,
            Permission.PATIENTS_READ.value,
            Permission.PATIENTS_UPDATE.value,
            Permission.HISTORIES_CREATE.value,
            Permission.HISTORIES_READ.value,
            Permission.HISTORIES_UPDATE.value,
            Permission.EXPORT_PDF.value,
            Permission.SETTINGS_READ.value,
        ],
        UserRole.RECEPCIONISTA.value: [
            # Solo gestión administrativa
            Permission.PATIENTS_CREATE.value,
            Permission.PATIENTS_READ.value,
            Permission.PATIENTS_UPDATE.value,
            Permission.SETTINGS_READ.value,
        ]
    }
    
    # Validaciones
    MIN_PASSWORD_LENGTH = 8
    MAX_PASSWORD_LENGTH = 128
    MIN_NAME_LENGTH = 2
    MAX_NAME_LENGTH = 100
    MAX_EMAIL_LENGTH = 255
    MAX_PHONE_LENGTH = 20
    MAX_ADDRESS_LENGTH = 255
    
    # Documentos
    DOCUMENT_TYPES = ["DNI", "PASAPORTE", "CEDULA", "OTRO"]
    
    # Géneros
    GENDERS = ["Masculino", "Femenino", "Otro", "No especificado"]
    
    # Estados civiles
    MARITAL_STATUSES = ["Soltero/a", "Casado/a", "Divorciado/a", "Viudo/a", "Unión libre"]
    
    # Grupos sanguíneos
    BLOOD_TYPES = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-", "No especificado"]
    
    # Paginación
    DEFAULT_PAGE_SIZE = 20
    MAX_PAGE_SIZE = 100
    
    # Fechas
    DATE_FORMAT = "%d/%m/%Y"
    DATETIME_FORMAT = "%d/%m/%Y %H:%M"
    TIME_FORMAT = "%H:%M"


class Messages:
    """Mensajes del sistema"""
    
    # Autenticación
    AUTH_LOGIN_SUCCESS = "Inicio de sesión exitoso"
    AUTH_LOGIN_ERROR = "Credenciales inválidas"
    AUTH_LOGOUT_SUCCESS = "Sesión cerrada correctamente"
    AUTH_SESSION_EXPIRED = "Su sesión ha expirado. Por favor, inicie sesión nuevamente."
    AUTH_UNAUTHORIZED = "No tiene permisos para realizar esta acción"
    
    # Usuarios
    USER_CREATED = "Usuario creado exitosamente"
    USER_UPDATED = "Usuario actualizado exitosamente"
    USER_DELETED = "Usuario eliminado exitosamente"
    USER_ACTIVATED = "Usuario activado exitosamente"
    USER_DEACTIVATED = "Usuario desactivado exitosamente"
    USER_NOT_FOUND = "Usuario no encontrado"
    USER_EMAIL_EXISTS = "El correo electrónico ya está registrado"
    
    # Pacientes
    PATIENT_CREATED = "Paciente registrado exitosamente"
    PATIENT_UPDATED = "Paciente actualizado exitosamente"
    PATIENT_NOT_FOUND = "Paciente no encontrado"
    PATIENT_DOCUMENT_EXISTS = "Ya existe un paciente con este documento"
    
    # Historias Clínicas
    HISTORY_CREATED = "Consulta registrada exitosamente"
    HISTORY_UPDATED = "Consulta actualizada exitosamente"
    HISTORY_NOT_FOUND = "Historia clínica no encontrada"
    
    # Exportación
    EXPORT_SUCCESS = "Documento exportado exitosamente"
    EXPORT_ERROR = "Error al exportar el documento"
    
    # Validaciones
    VALIDATION_REQUIRED = "Este campo es obligatorio"
    VALIDATION_EMAIL = "Ingrese un correo electrónico válido"
    VALIDATION_MIN_LENGTH = "Debe tener al menos {min} caracteres"
    VALIDATION_MAX_LENGTH = "Debe tener máximo {max} caracteres"
    VALIDATION_PASSWORD_MATCH = "Las contraseñas no coinciden"
    VALIDATION_INVALID_DATE = "Fecha inválida"
    
    # Errores generales
    ERROR_GENERIC = "Ha ocurrido un error. Por favor, intente nuevamente."
    ERROR_CONNECTION = "Error de conexión. Verifique su conexión a internet."
    ERROR_DATABASE = "Error al acceder a la base de datos"
    ERROR_UNEXPECTED = "Error inesperado del sistema"
    
    # Confirmaciones
    CONFIRM_DELETE = "¿Está seguro de eliminar este registro?"
    CONFIRM_LOGOUT = "¿Está seguro de cerrar sesión?"
    CONFIRM_EXIT = "¿Está seguro de salir? Hay cambios sin guardar."


class AnimationDurations:
    """Duraciones de animaciones en milisegundos"""
    FAST = 150
    NORMAL = 250
    SLOW = 400
    VERY_SLOW = 600


class Colors:
    """Colores de la aplicación (tema oscuro)"""
    PRIMARY = "#3B82F6"
    PRIMARY_HOVER = "#2563EB"
    PRIMARY_LIGHT = "#60A5FA"
    
    SECONDARY = "#10B981"
    SECONDARY_HOVER = "#059669"
    
    DANGER = "#EF4444"
    DANGER_HOVER = "#DC2626"
    
    WARNING = "#F59E0B"
    WARNING_HOVER = "#D97706"
    
    INFO = "#06B6D4"
    
    BACKGROUND = "#0F172A"
    SURFACE = "#1E293B"
    SURFACE_LIGHT = "#334155"
    
    TEXT_PRIMARY = "#F8FAFC"
    TEXT_SECONDARY = "#94A3B8"
    TEXT_MUTED = "#64748B"
    
    BORDER = "#334155"
    BORDER_LIGHT = "#475569"
    
    SUCCESS = "#10B981"
    ERROR = "#EF4444"
