"""
Gestor de animaciones
"""

from typing import Optional, Callable
from PySide6.QtCore import QPropertyAnimation, QEasingCurve, QAbstractAnimation
from PySide6.QtWidgets import QWidget

from ...core.constants import AnimationDurations


class AnimationManager:
    """
    Gestor de animaciones para la aplicación.
    Proporciona animaciones comunes reutilizables.
    """
    
    @staticmethod
    def fade_in(
        widget: QWidget,
        duration: int = AnimationDurations.NORMAL,
        on_finished: Optional[Callable] = None
    ) -> QPropertyAnimation:
        """
        Animación de fade in
        
        Args:
            widget: Widget a animar
            duration: Duración en ms
            on_finished: Callback al terminar
            
        Returns:
            La animación creada
        """
        widget.setWindowOpacity(0)
        widget.show()
        
        animation = QPropertyAnimation(widget, b"windowOpacity")
        animation.setDuration(duration)
        animation.setStartValue(0.0)
        animation.setEndValue(1.0)
        animation.setEasingCurve(QEasingCurve.InOutQuad)
        
        if on_finished:
            animation.finished.connect(on_finished)
        
        animation.start(QAbstractAnimation.DeleteWhenStopped)
        return animation
    
    @staticmethod
    def fade_out(
        widget: QWidget,
        duration: int = AnimationDurations.NORMAL,
        on_finished: Optional[Callable] = None
    ) -> QPropertyAnimation:
        """
        Animación de fade out
        
        Args:
            widget: Widget a animar
            duration: Duración en ms
            on_finished: Callback al terminar
            
        Returns:
            La animación creada
        """
        animation = QPropertyAnimation(widget, b"windowOpacity")
        animation.setDuration(duration)
        animation.setStartValue(1.0)
        animation.setEndValue(0.0)
        animation.setEasingCurve(QEasingCurve.InOutQuad)
        
        def on_finish():
            widget.hide()
            if on_finished:
                on_finished()
        
        animation.finished.connect(on_finish)
        animation.start(QAbstractAnimation.DeleteWhenStopped)
        return animation
    
    @staticmethod
    def slide_in_from_left(
        widget: QWidget,
        duration: int = AnimationDurations.SLOW,
        on_finished: Optional[Callable] = None
    ) -> QPropertyAnimation:
        """
        Animación de slide in desde la izquierda
        
        Args:
            widget: Widget a animar
            duration: Duración en ms
            on_finished: Callback al terminar
            
        Returns:
            La animación creada
        """
        parent = widget.parentWidget()
        if not parent:
            return None
        
        start_x = -widget.width()
        end_x = widget.x()
        
        widget.move(start_x, widget.y())
        widget.show()
        
        animation = QPropertyAnimation(widget, b"pos")
        animation.setDuration(duration)
        animation.setStartValue(widget.pos())
        animation.setEndValue(widget.pos() + (end_x - start_x, 0))
        animation.setEasingCurve(QEasingCurve.OutCubic)
        
        if on_finished:
            animation.finished.connect(on_finished)
        
        animation.start(QAbstractAnimation.DeleteWhenStopped)
        return animation
    
    @staticmethod
    def animate_width(
        widget: QWidget,
        target_width: int,
        duration: int = AnimationDurations.NORMAL,
        on_finished: Optional[Callable] = None
    ) -> QPropertyAnimation:
        """
        Anima el ancho de un widget
        
        Args:
            widget: Widget a animar
            target_width: Ancho objetivo
            duration: Duración en ms
            on_finished: Callback al terminar
            
        Returns:
            La animación creada
        """
        animation = QPropertyAnimation(widget, b"minimumWidth")
        animation.setDuration(duration)
        animation.setStartValue(widget.width())
        animation.setEndValue(target_width)
        animation.setEasingCurve(QEasingCurve.InOutCubic)
        
        # También animar maximumWidth si es necesario
        anim_max = QPropertyAnimation(widget, b"maximumWidth")
        anim_max.setDuration(duration)
        anim_max.setStartValue(widget.width())
        anim_max.setEndValue(target_width)
        anim_max.setEasingCurve(QEasingCurve.InOutCubic)
        
        if on_finished:
            animation.finished.connect(on_finished)
        
        animation.start(QAbstractAnimation.DeleteWhenStopped)
        anim_max.start(QAbstractAnimation.DeleteWhenStopped)
        
        return animation
    
    @staticmethod
    def pulse(
        widget: QWidget,
        duration: int = AnimationDurations.NORMAL,
        scale: float = 1.05
    ) -> QPropertyAnimation:
        """
        Animación de pulso (escala)
        
        Args:
            widget: Widget a animar
            duration: Duración en ms
            scale: Factor de escala
            
        Returns:
            La animación creada
        """
        # Nota: Para escalar widgets en Qt necesitamos usar QGraphicsView
        # o transformaciones. Esta es una versión simplificada.
        animation = QPropertyAnimation(widget, b"styleSheet")
        animation.setDuration(duration)
        animation.setKeyValueAt(0, widget.styleSheet())
        animation.setKeyValueAt(0.5, widget.styleSheet() + " padding: 2px;")
        animation.setKeyValueAt(1, widget.styleSheet())
        animation.setEasingCurve(QEasingCurve.InOutQuad)
        
        animation.start(QAbstractAnimation.DeleteWhenStopped)
        return animation
    
    @staticmethod
    def shake(
        widget: QWidget,
        duration: int = AnimationDurations.NORMAL,
        intensity: int = 10
    ) -> QPropertyAnimation:
        """
        Animación de shake (para errores)
        
        Args:
            widget: Widget a animar
            duration: Duración en ms
            intensity: Intensidad del shake
            
        Returns:
            La animación creada
        """
        original_pos = widget.pos()
        
        animation = QPropertyAnimation(widget, b"pos")
        animation.setDuration(duration)
        
        # Crear keyframes para el shake
        steps = 8
        for i in range(steps + 1):
            progress = i / steps
            offset = intensity if i % 2 == 0 else -intensity
            if i == 0 or i == steps:
                offset = 0
            animation.setKeyValueAt(
                progress,
                original_pos + (offset, 0)
            )
        
        animation.setEasingCurve(QEasingCurve.InOutQuad)
        animation.start(QAbstractAnimation.DeleteWhenStopped)
        
        return animation
