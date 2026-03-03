"""
Transiciones entre vistas
"""

from typing import Optional, Callable
from PySide6.QtCore import QPropertyAnimation, QEasingCurve, QParallelAnimationGroup, QPoint
from PySide6.QtWidgets import QWidget, QStackedWidget

from ...core.constants import AnimationDurations


class FadeTransition:
    """Transición de fade entre widgets"""
    
    @staticmethod
    def transition(
        stacked_widget: QStackedWidget,
        to_index: int,
        duration: int = AnimationDurations.NORMAL
    ) -> None:
        """
        Realiza una transición de fade
        
        Args:
            stacked_widget: El stacked widget
            to_index: Índice de la vista destino
            duration: Duración de la animación
        """
        current_widget = stacked_widget.currentWidget()
        next_widget = stacked_widget.widget(to_index)
        
        if not current_widget or not next_widget:
            stacked_widget.setCurrentIndex(to_index)
            return
        
        # Fade out del actual
        fade_out = QPropertyAnimation(current_widget, b"windowOpacity")
        fade_out.setDuration(duration // 2)
        fade_out.setStartValue(1.0)
        fade_out.setEndValue(0.0)
        
        def on_fade_out_finished():
            stacked_widget.setCurrentIndex(to_index)
            next_widget.setWindowOpacity(0)
            
            # Fade in del siguiente
            fade_in = QPropertyAnimation(next_widget, b"windowOpacity")
            fade_in.setDuration(duration // 2)
            fade_in.setStartValue(0.0)
            fade_in.setEndValue(1.0)
            fade_in.start()
        
        fade_out.finished.connect(on_fade_out_finished)
        fade_out.start()


class SlideTransition:
    """Transición de slide entre widgets"""
    
    @staticmethod
    def transition(
        stacked_widget: QStackedWidget,
        to_index: int,
        direction: str = "left",
        duration: int = AnimationDurations.SLOW
    ) -> None:
        """
        Realiza una transición de slide
        
        Args:
            stacked_widget: El stacked widget
            to_index: Índice de la vista destino
            direction: Dirección del slide ('left', 'right', 'up', 'down')
            duration: Duración de la animación
        """
        current_widget = stacked_widget.currentWidget()
        next_widget = stacked_widget.widget(to_index)
        
        if not current_widget or not next_widget:
            stacked_widget.setCurrentIndex(to_index)
            return
        
        width = stacked_widget.width()
        height = stacked_widget.height()
        
        # Determinar direcciones
        if direction == "left":
            current_end = QPoint(-width, 0)
            next_start = QPoint(width, 0)
        elif direction == "right":
            current_end = QPoint(width, 0)
            next_start = QPoint(-width, 0)
        elif direction == "up":
            current_end = QPoint(0, -height)
            next_start = QPoint(0, height)
        else:  # down
            current_end = QPoint(0, height)
            next_start = QPoint(0, -height)
        
        # Preparar siguiente widget
        next_widget.move(next_start)
        next_widget.show()
        next_widget.raise_()
        
        # Animaciones
        anim_current = QPropertyAnimation(current_widget, b"pos")
        anim_current.setDuration(duration)
        anim_current.setStartValue(QPoint(0, 0))
        anim_current.setEndValue(current_end)
        anim_current.setEasingCurve(QEasingCurve.InOutCubic)
        
        anim_next = QPropertyAnimation(next_widget, b"pos")
        anim_next.setDuration(duration)
        anim_next.setStartValue(next_start)
        anim_next.setEndValue(QPoint(0, 0))
        anim_next.setEasingCurve(QEasingCurve.InOutCubic)
        
        # Grupo de animaciones
        group = QParallelAnimationGroup()
        group.addAnimation(anim_current)
        group.addAnimation(anim_next)
        
        def on_finished():
            stacked_widget.setCurrentIndex(to_index)
            current_widget.move(0, 0)
        
        group.finished.connect(on_finished)
        group.start()


class CrossFadeTransition:
    """Transición de crossfade (ambos visibles simultáneamente)"""
    
    @staticmethod
    def transition(
        stacked_widget: QStackedWidget,
        to_index: int,
        duration: int = AnimationDurations.NORMAL
    ) -> None:
        """
        Realiza una transición de crossfade
        
        Args:
            stacked_widget: El stacked widget
            to_index: Índice de la vista destino
            duration: Duración de la animación
        """
        current_widget = stacked_widget.currentWidget()
        next_widget = stacked_widget.widget(to_index)
        
        if not current_widget or not next_widget:
            stacked_widget.setCurrentIndex(to_index)
            return
        
        # Mostrar siguiente widget encima
        next_widget.setWindowOpacity(0)
        next_widget.show()
        next_widget.raise_()
        
        # Animar opacidad del siguiente
        fade_in = QPropertyAnimation(next_widget, b"windowOpacity")
        fade_in.setDuration(duration)
        fade_in.setStartValue(0.0)
        fade_in.setEndValue(1.0)
        fade_in.setEasingCurve(QEasingCurve.InOutQuad)
        
        def on_finished():
            stacked_widget.setCurrentIndex(to_index)
            current_widget.setWindowOpacity(1)
        
        fade_in.finished.connect(on_finished)
        fade_in.start()
