"""
Helpers para manejo de strings
"""

import re
import unicodedata
from typing import Optional


class StringHelpers:
    """Utilidades para manejo de strings"""
    
    @staticmethod
    def normalize(text: str) -> str:
        """Normaliza texto eliminando acentos"""
        if not text:
            return ""
        return ''.join(
            c for c in unicodedata.normalize('NFD', text)
            if unicodedata.category(c) != 'Mn'
        )
    
    @staticmethod
    def slugify(text: str) -> str:
        """Convierte texto a slug (URL-friendly)"""
        if not text:
            return ""
        # Normalizar y convertir a minúsculas
        text = StringHelpers.normalize(text).lower()
        # Reemplazar espacios y caracteres no alfanuméricos
        text = re.sub(r'[^\w\s-]', '', text)
        text = re.sub(r'[-\s]+', '-', text)
        return text.strip('-')
    
    @staticmethod
    def camel_to_snake(name: str) -> str:
        """Convierte CamelCase a snake_case"""
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()
    
    @staticmethod
    def snake_to_camel(name: str) -> str:
        """Convierte snake_case a CamelCase"""
        components = name.split('_')
        return components[0] + ''.join(x.title() for x in components[1:])
    
    @staticmethod
    def truncate(text: str, max_length: int, suffix: str = "...") -> str:
        """Trunca texto a longitud máxima"""
        if not text or len(text) <= max_length:
            return text
        return text[:max_length - len(suffix)] + suffix
    
    @staticmethod
    def capitalize_words(text: str) -> str:
        """Capitaliza cada palabra"""
        if not text:
            return ""
        return ' '.join(word.capitalize() for word in text.split())
    
    @staticmethod
    def remove_extra_spaces(text: str) -> str:
        """Elimina espacios extra"""
        if not text:
            return ""
        return ' '.join(text.split())
    
    @staticmethod
    def is_valid_email(email: str) -> bool:
        """Valida formato de email"""
        if not email:
            return False
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def mask_email(email: str) -> str:
        """Enmascara un email para mostrar"""
        if not email or '@' not in email:
            return email
        local, domain = email.split('@')
        if len(local) <= 2:
            masked_local = local
        else:
            masked_local = local[0] + '*' * (len(local) - 2) + local[-1]
        return f"{masked_local}@{domain}"
    
    @staticmethod
    def format_phone(phone: str) -> str:
        """Formatea número de teléfono"""
        if not phone:
            return ""
        digits = re.sub(r'\D', '', phone)
        if len(digits) == 10:
            return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
        elif len(digits) == 8:
            return f"{digits[:4]}-{digits[4:]}"
        return phone
    
    @staticmethod
    def contains_only_digits(text: str) -> bool:
        """Verifica si contiene solo dígitos"""
        return text.isdigit() if text else False
    
    @staticmethod
    def contains_only_letters(text: str) -> bool:
        """Verifica si contiene solo letras"""
        return text.isalpha() if text else False
    
    @staticmethod
    def is_empty_or_whitespace(text: Optional[str]) -> bool:
        """Verifica si está vacío o solo tiene espacios"""
        return text is None or not text.strip()
    
    @staticmethod
    def safe_strip(text: Optional[str]) -> str:
        """Strip seguro que maneja None"""
        return text.strip() if text else ""
    
    @staticmethod
    def pluralize(count: int, singular: str, plural: Optional[str] = None) -> str:
        """Retorna forma plural según cantidad"""
        if count == 1:
            return f"{count} {singular}"
        return f"{count} {plural or singular + 's'}"
    
    @staticmethod
    def generate_initials(first_name: str, last_name: str) -> str:
        """Genera iniciales a partir de nombre y apellido"""
        initials = ""
        if first_name:
            initials += first_name[0].upper()
        if last_name:
            initials += last_name[0].upper()
        return initials or "?"
