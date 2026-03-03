"""
Contenedor de dependencias - Inyección de dependencias
Implementa el patrón Service Locator para inversión de dependencias
"""

from typing import Dict, Type, TypeVar, Optional, Any
from dataclasses import dataclass
import inspect

T = TypeVar('T')


class DependencyContainer:
    """
    Contenedor de dependencias para inyección de dependencias.
    Implementa el patrón Service Locator.
    """
    
    _instance: Optional['DependencyContainer'] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._services: Dict[Type, Any] = {}
            cls._instance._factories: Dict[Type, callable] = {}
        return cls._instance
    
    def register(self, interface: Type[T], implementation: T) -> None:
        """
        Registra una implementación para una interfaz
        
        Args:
            interface: La interfaz o tipo abstracto
            implementation: La implementación concreta
        """
        self._services[interface] = implementation
    
    def register_factory(self, interface: Type[T], factory: callable) -> None:
        """
        Registra una factory para crear instancias bajo demanda
        
        Args:
            interface: La interfaz o tipo abstracto
            factory: Función factory que crea la instancia
        """
        self._factories[interface] = factory
    
    def resolve(self, interface: Type[T]) -> T:
        """
        Resuelve una dependencia por su interfaz
        
        Args:
            interface: La interfaz a resolver
            
        Returns:
            La implementación registrada
            
        Raises:
            KeyError: Si no hay implementación registrada
        """
        # Primero buscar en servicios singleton
        if interface in self._services:
            return self._services[interface]
        
        # Luego buscar en factories
        if interface in self._factories:
            instance = self._factories[interface]()
            # Cachear como singleton
            self._services[interface] = instance
            return instance
        
        raise KeyError(f"No hay implementación registrada para {interface.__name__}")
    
    def try_resolve(self, interface: Type[T]) -> Optional[T]:
        """
        Intenta resolver una dependencia, retorna None si no existe
        
        Args:
            interface: La interfaz a resolver
            
        Returns:
            La implementación o None
        """
        try:
            return self.resolve(interface)
        except KeyError:
            return None
    
    def is_registered(self, interface: Type) -> bool:
        """Verifica si una interfaz está registrada"""
        return interface in self._services or interface in self._factories
    
    def unregister(self, interface: Type) -> None:
        """Elimina una interfaz del contenedor"""
        self._services.pop(interface, None)
        self._factories.pop(interface, None)
    
    def clear(self) -> None:
        """Limpia todas las dependencias"""
        self._services.clear()
        self._factories.clear()
    
    def build(self, cls: Type[T]) -> T:
        """
        Construye una clase inyectando sus dependencias automáticamente
        
        Args:
            cls: La clase a construir
            
        Returns:
            Instancia de la clase con dependencias inyectadas
        """
        # Obtener firma del constructor
        sig = inspect.signature(cls.__init__)
        params = list(sig.parameters.items())[1:]  # Excluir 'self'
        
        kwargs = {}
        for name, param in params:
            if param.annotation != inspect.Parameter.empty:
                # Intentar resolver la dependencia
                dependency = self.try_resolve(param.annotation)
                if dependency is not None:
                    kwargs[name] = dependency
                elif param.default != inspect.Parameter.empty:
                    kwargs[name] = param.default
                else:
                    raise ValueError(
                        f"No se puede resolver dependencia '{name}' de tipo {param.annotation}"
                    )
            elif param.default != inspect.Parameter.empty:
                kwargs[name] = param.default
        
        return cls(**kwargs)


# Función helper para obtener el contenedor
def get_container() -> DependencyContainer:
    """Obtiene la instancia singleton del contenedor"""
    return DependencyContainer()


# Decorador para inyección de dependencias
def inject(func):
    """
    Decorador para inyectar dependencias automáticamente en funciones
    
    Usage:
        @inject
        def my_function(auth_service: IAuthService):
            ...
    """
    sig = inspect.signature(func)
    params = list(sig.parameters.items())
    container = get_container()
    
    def wrapper(*args, **kwargs):
        for name, param in params:
            if name not in kwargs and param.annotation != inspect.Parameter.empty:
                dependency = container.try_resolve(param.annotation)
                if dependency is not None:
                    kwargs[name] = dependency
        return func(*args, **kwargs)
    
    return wrapper
