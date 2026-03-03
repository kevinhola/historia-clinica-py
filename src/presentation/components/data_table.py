"""
Tabla de datos personalizada
"""

from typing import List, Dict, Any, Optional, Callable
from PySide6.QtWidgets import (
    QTableWidget, QTableWidgetItem, QHeaderView, 
    QAbstractItemView, QWidget, QHBoxLayout, QPushButton
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor

from ..styles.style_manager import get_style_manager


class ActionButton(QPushButton):
    """Botón de acción para la tabla"""
    
    def __init__(self, icon: str, tooltip: str, callback: Callable, parent=None):
        super().__init__(icon, parent)
        self.setFixedSize(32, 32)
        self.setToolTip(tooltip)
        self.setCursor(Qt.PointingHandCursor)
        self.clicked.connect(callback)
        
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                border: none;
                border-radius: 6px;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {theme.surface_hover};
            }}
        """)


class DataTable(QTableWidget):
    """Tabla de datos con funcionalidades adicionales"""
    
    row_clicked = Signal(int)  # Emite el índice de la fila
    row_double_clicked = Signal(int)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        
        self._columns: List[Dict[str, Any]] = []
        self._data: List[Dict[str, Any]] = []
        self._actions: List[Dict[str, Any]] = []
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la UI de la tabla"""
        # Configuración básica
        self.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.setSelectionMode(QAbstractItemView.SingleSelection)
        self.setAlternatingRowColors(True)
        self.setShowGrid(False)
        self.setWordWrap(False)
        
        # Headers
        header = self.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        header.setDefaultAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        header.setFixedHeight(48)
        
        # Ocultar índice de filas
        self.verticalHeader().setVisible(False)
        
        # Conectar señales
        self.cellClicked.connect(self._on_cell_clicked)
        self.cellDoubleClicked.connect(self._on_cell_double_clicked)
        
        # Estilos
        self.update_style()
    
    def update_style(self):
        """Actualiza los estilos"""
        theme = get_style_manager().theme
        self.setStyleSheet(f"""
            QTableWidget {{
                background-color: {theme.background};
                border: 1px solid {theme.border};
                border-radius: 8px;
                gridline-color: transparent;
            }}
            QTableWidget::item {{
                padding: 12px 8px;
                border-bottom: 1px solid {theme.border};
                color: {theme.text_primary};
            }}
            QTableWidget::item:selected {{
                background-color: {theme.primary}20;
                color: {theme.text_primary};
            }}
            QHeaderView::section {{
                background-color: {theme.table_header_bg};
                color: {theme.text_secondary};
                padding: 12px 8px;
                border: none;
                border-bottom: 2px solid {theme.border};
                font-weight: 600;
            }}
        """)
    
    def set_columns(self, columns: List[Dict[str, Any]]):
        """
        Define las columnas de la tabla
        
        Args:
            columns: Lista de diccionarios con 'key', 'title', 'width', 'formatter'
        """
        self._columns = columns
        self.setColumnCount(len(columns) + (1 if self._actions else 0))
        
        headers = [col['title'] for col in columns]
        if self._actions:
            headers.append("Acciones")
        
        self.setHorizontalHeaderLabels(headers)
        
        # Configurar anchos
        for i, col in enumerate(columns):
            width = col.get('width')
            if width:
                if width == 'fixed':
                    self.horizontalHeader().setSectionResizeMode(i, QHeaderView.Fixed)
                elif width == 'stretch':
                    self.horizontalHeader().setSectionResizeMode(i, QHeaderView.Stretch)
    
    def set_actions(self, actions: List[Dict[str, Any]]):
        """
        Define las acciones disponibles para cada fila
        
        Args:
            actions: Lista de diccionarios con 'icon', 'tooltip', 'callback'
        """
        self._actions = actions
    
    def set_data(self, data: List[Dict[str, Any]]):
        """
        Carga datos en la tabla
        
        Args:
            data: Lista de diccionarios con los datos
        """
        self._data = data
        self.setRowCount(len(data))
        
        for row_idx, row_data in enumerate(data):
            for col_idx, col in enumerate(self._columns):
                key = col['key']
                value = row_data.get(key, "")
                
                # Aplicar formatter si existe
                formatter = col.get('formatter')
                if formatter:
                    value = formatter(value)
                
                item = QTableWidgetItem(str(value) if value is not None else "")
                item.setData(Qt.UserRole, row_data)  # Guardar datos completos
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.setItem(row_idx, col_idx, item)
            
            # Agregar botones de acción
            if self._actions:
                actions_widget = QWidget()
                actions_layout = QHBoxLayout(actions_widget)
                actions_layout.setContentsMargins(4, 2, 4, 2)
                actions_layout.setSpacing(4)
                
                for action in self._actions:
                    btn = ActionButton(
                        action['icon'],
                        action['tooltip'],
                        lambda checked, r=row_idx, a=action: a['callback'](self._data[r])
                    )
                    actions_layout.addWidget(btn)
                
                actions_layout.addStretch()
                self.setCellWidget(row_idx, len(self._columns), actions_widget)
        
        # Ajustar altura de filas
        self.resizeRowsToContents()
    
    def get_selected_row_data(self) -> Optional[Dict[str, Any]]:
        """Obtiene los datos de la fila seleccionada"""
        selected = self.selectedItems()
        if selected:
            return selected[0].data(Qt.UserRole)
        return None
    
    def _on_cell_clicked(self, row: int, column: int):
        """Maneja click en celda"""
        self.row_clicked.emit(row)
    
    def _on_cell_double_clicked(self, row: int, column: int):
        """Maneja doble click en celda"""
        self.row_double_clicked.emit(row)
    
    def clear_data(self):
        """Limpia todos los datos"""
        self.setRowCount(0)
        self._data = []
    
    def refresh(self):
        """Refresca la tabla con los datos actuales"""
        self.set_data(self._data)
