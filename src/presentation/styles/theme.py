"""
Definición de temas de la aplicación
"""

from dataclasses import dataclass
from typing import Dict


@dataclass
class Theme:
    """Definición de un tema"""
    
    # Colores principales
    primary: str
    primary_hover: str
    primary_light: str
    
    secondary: str
    secondary_hover: str
    
    danger: str
    danger_hover: str
    
    warning: str
    warning_hover: str
    
    info: str
    
    success: str
    error: str
    
    # Colores de fondo
    background: str
    surface: str
    surface_light: str
    surface_hover: str
    
    # Colores de texto
    text_primary: str
    text_secondary: str
    text_muted: str
    text_on_primary: str
    text_on_danger: str
    
    # Bordes
    border: str
    border_light: str
    
    # Sidebar
    sidebar_bg: str
    sidebar_hover: str
    sidebar_active: str
    sidebar_text: str
    
    # Componentes
    input_bg: str
    input_border: str
    input_focus: str
    
    button_bg: str
    button_hover: str
    button_text: str
    
    # Tablas
    table_header_bg: str
    table_row_even: str
    table_row_odd: str
    table_row_hover: str
    
    # Scrollbar
    scrollbar_bg: str
    scrollbar_thumb: str
    scrollbar_thumb_hover: str


class DarkTheme(Theme):
    """Tema oscuro profesional"""
    
    def __init__(self):
        super().__init__(
            # Colores principales
            primary="#3B82F6",
            primary_hover="#2563EB",
            primary_light="#60A5FA",
            
            secondary="#10B981",
            secondary_hover="#059669",
            
            danger="#EF4444",
            danger_hover="#DC2626",
            
            warning="#F59E0B",
            warning_hover="#D97706",
            
            info="#06B6D4",
            
            success="#10B981",
            error="#EF4444",
            
            # Colores de fondo
            background="#0F172A",
            surface="#1E293B",
            surface_light="#334155",
            surface_hover="#475569",
            
            # Colores de texto
            text_primary="#F8FAFC",
            text_secondary="#94A3B8",
            text_muted="#64748B",
            text_on_primary="#FFFFFF",
            text_on_danger="#FFFFFF",
            
            # Bordes
            border="#334155",
            border_light="#475569",
            
            # Sidebar
            sidebar_bg="#1E293B",
            sidebar_hover="#334155",
            sidebar_active="#3B82F620",
            sidebar_text="#94A3B8",
            
            # Componentes
            input_bg="#0F172A",
            input_border="#334155",
            input_focus="#3B82F6",
            
            button_bg="#3B82F6",
            button_hover="#2563EB",
            button_text="#FFFFFF",
            
            # Tablas
            table_header_bg="#1E293B",
            table_row_even="#0F172A",
            table_row_odd="#1E293B",
            table_row_hover="#33415540",
            
            # Scrollbar
            scrollbar_bg="#1E293B",
            scrollbar_thumb="#475569",
            scrollbar_thumb_hover="#64748B",
        )
    
    def get_stylesheet(self) -> str:
        """Genera la hoja de estilos QSS"""
        return f"""
        /* ===== ESTILOS GLOBALES ===== */
        QMainWindow {{
            background-color: {self.background};
        }}
        
        QWidget {{
            background-color: {self.background};
            color: {self.text_primary};
            font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
            font-size: 13px;
        }}
        
        /* ===== BOTONES ===== */
        QPushButton {{
            background-color: {self.button_bg};
            color: {self.button_text};
            border: none;
            border-radius: 6px;
            padding: 10px 20px;
            font-weight: 500;
            min-height: 36px;
        }}
        
        QPushButton:hover {{
            background-color: {self.button_hover};
        }}
        
        QPushButton:pressed {{
            background-color: {self.primary};
        }}
        
        QPushButton:disabled {{
            background-color: {self.surface_light};
            color: {self.text_muted};
        }}
        
        QPushButton#danger {{
            background-color: {self.danger};
        }}
        
        QPushButton#danger:hover {{
            background-color: {self.danger_hover};
        }}
        
        QPushButton#secondary {{
            background-color: {self.surface_light};
            color: {self.text_primary};
            border: 1px solid {self.border};
        }}
        
        QPushButton#secondary:hover {{
            background-color: {self.surface_hover};
        }}
        
        /* ===== INPUTS ===== */
        QLineEdit, QTextEdit, QPlainTextEdit {{
            background-color: {self.input_bg};
            border: 1px solid {self.input_border};
            border-radius: 6px;
            padding: 8px 12px;
            color: {self.text_primary};
            selection-background-color: {self.primary};
        }}
        
        QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus {{
            border: 1px solid {self.input_focus};
        }}
        
        QLineEdit:disabled, QTextEdit:disabled {{
            background-color: {self.surface};
            color: {self.text_muted};
        }}
        
        /* ===== COMBO BOX ===== */
        QComboBox {{
            background-color: {self.input_bg};
            border: 1px solid {self.input_border};
            border-radius: 6px;
            padding: 8px 12px;
            min-height: 20px;
        }}
        
        QComboBox:hover {{
            border: 1px solid {self.input_focus};
        }}
        
        QComboBox::drop-down {{
            border: none;
            width: 24px;
        }}
        
        QComboBox QAbstractItemView {{
            background-color: {self.surface};
            border: 1px solid {self.border};
            border-radius: 6px;
            selection-background-color: {self.primary};
        }}
        
        /* ===== TABLAS ===== */
        QTableWidget {{
            background-color: {self.background};
            border: 1px solid {self.border};
            border-radius: 8px;
            gridline-color: {self.border};
        }}
        
        QTableWidget::item {{
            padding: 12px 8px;
            border-bottom: 1px solid {self.border};
        }}
        
        QTableWidget::item:selected {{
            background-color: {self.primary}40;
            color: {self.text_primary};
        }}
        
        QHeaderView::section {{
            background-color: {self.table_header_bg};
            color: {self.text_secondary};
            padding: 12px 8px;
            border: none;
            border-bottom: 2px solid {self.border};
            font-weight: 600;
        }}
        
        /* ===== SCROLLBAR ===== */
        QScrollBar:vertical {{
            background-color: {self.scrollbar_bg};
            width: 12px;
            border-radius: 6px;
        }}
        
        QScrollBar::handle:vertical {{
            background-color: {self.scrollbar_thumb};
            border-radius: 6px;
            min-height: 30px;
        }}
        
        QScrollBar::handle:vertical:hover {{
            background-color: {self.scrollbar_thumb_hover};
        }}
        
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        
        QScrollBar:horizontal {{
            background-color: {self.scrollbar_bg};
            height: 12px;
            border-radius: 6px;
        }}
        
        QScrollBar::handle:horizontal {{
            background-color: {self.scrollbar_thumb};
            border-radius: 6px;
            min-width: 30px;
        }}
        
        /* ===== TABS ===== */
        QTabWidget::pane {{
            border: 1px solid {self.border};
            border-radius: 8px;
            background-color: {self.surface};
        }}
        
        QTabBar::tab {{
            background-color: {self.surface};
            color: {self.text_secondary};
            padding: 12px 24px;
            border: none;
            border-bottom: 2px solid transparent;
        }}
        
        QTabBar::tab:selected {{
            color: {self.primary};
            border-bottom: 2px solid {self.primary};
        }}
        
        QTabBar::tab:hover:!selected {{
            color: {self.text_primary};
        }}
        
        /* ===== GROUP BOX ===== */
        QGroupBox {{
            background-color: {self.surface};
            border: 1px solid {self.border};
            border-radius: 8px;
            margin-top: 12px;
            padding-top: 12px;
            font-weight: 600;
        }}
        
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: 12px;
            padding: 0 8px;
            color: {self.text_secondary};
        }}
        
        /* ===== LABELS ===== */
        QLabel {{
            color: {self.text_primary};
        }}
        
        QLabel#title {{
            font-size: 24px;
            font-weight: 700;
            color: {self.text_primary};
        }}
        
        QLabel#subtitle {{
            font-size: 16px;
            color: {self.text_secondary};
        }}
        
        QLabel#label-muted {{
            color: {self.text_muted};
            font-size: 12px;
        }}
        
        /* ===== MENU ===== */
        QMenu {{
            background-color: {self.surface};
            border: 1px solid {self.border};
            border-radius: 6px;
            padding: 8px;
        }}
        
        QMenu::item {{
            padding: 8px 24px;
            border-radius: 4px;
        }}
        
        QMenu::item:selected {{
            background-color: {self.surface_hover};
        }}
        
        /* ===== TOOLTIP ===== */
        QToolTip {{
            background-color: {self.surface};
            color: {self.text_primary};
            border: 1px solid {self.border};
            border-radius: 4px;
            padding: 8px;
        }}
        
        /* ===== SPLITTER ===== */
        QSplitter::handle {{
            background-color: {self.border};
        }}
        
        QSplitter::handle:horizontal {{
            width: 2px;
        }}
        
        QSplitter::handle:vertical {{
            height: 2px;
        }}
        """
