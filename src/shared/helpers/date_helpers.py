"""
Helpers para manejo de fechas
"""

from datetime import datetime, date, timedelta
from typing import Optional, Union

from ...core.constants import AppConstants


class DateHelpers:
    """Utilidades para manejo de fechas"""
    
    @staticmethod
    def format_date(d: Optional[Union[date, datetime]], 
                    format_str: str = AppConstants.DATE_FORMAT) -> str:
        """Formatea una fecha según el formato especificado"""
        if d is None:
            return ""
        return d.strftime(format_str)
    
    @staticmethod
    def format_datetime(dt: Optional[datetime], 
                        format_str: str = AppConstants.DATETIME_FORMAT) -> str:
        """Formatea un datetime según el formato especificado"""
        if dt is None:
            return ""
        return dt.strftime(format_str)
    
    @staticmethod
    def parse_date(date_str: str, 
                   format_str: str = AppConstants.DATE_FORMAT) -> Optional[date]:
        """Parsea un string a fecha"""
        if not date_str:
            return None
        try:
            return datetime.strptime(date_str, format_str).date()
        except ValueError:
            return None
    
    @staticmethod
    def parse_datetime(datetime_str: str,
                       format_str: str = AppConstants.DATETIME_FORMAT) -> Optional[datetime]:
        """Parsea un string a datetime"""
        if not datetime_str:
            return None
        try:
            return datetime.strptime(datetime_str, format_str)
        except ValueError:
            return None
    
    @staticmethod
    def calculate_age(birth_date: date) -> int:
        """Calcula la edad a partir de la fecha de nacimiento"""
        today = date.today()
        age = today.year - birth_date.year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1
        return age
    
    @staticmethod
    def is_adult(birth_date: date, adult_age: int = 18) -> bool:
        """Verifica si es mayor de edad"""
        return DateHelpers.calculate_age(birth_date) >= adult_age
    
    @staticmethod
    def add_days(d: date, days: int) -> date:
        """Agrega días a una fecha"""
        return d + timedelta(days=days)
    
    @staticmethod
    def add_months(d: date, months: int) -> date:
        """Agrega meses a una fecha"""
        month = d.month - 1 + months
        year = d.year + month // 12
        month = month % 12 + 1
        day = min(d.day, [31, 29 if year % 4 == 0 else 28, 31, 30, 31, 30, 
                          31, 31, 30, 31, 30, 31][month - 1])
        return date(year, month, day)
    
    @staticmethod
    def get_first_day_of_month(d: date) -> date:
        """Obtiene el primer día del mes"""
        return d.replace(day=1)
    
    @staticmethod
    def get_last_day_of_month(d: date) -> date:
        """Obtiene el último día del mes"""
        next_month = d.replace(day=28) + timedelta(days=4)
        return next_month - timedelta(days=next_month.day)
    
    @staticmethod
    def days_between(start: date, end: date) -> int:
        """Calcula días entre dos fechas"""
        return (end - start).days
    
    @staticmethod
    def is_weekend(d: date) -> bool:
        """Verifica si es fin de semana"""
        return d.weekday() >= 5
    
    @staticmethod
    def get_relative_date(d: date) -> str:
        """Retorna fecha relativa (hoy, ayer, etc.)"""
        today = date.today()
        delta = (today - d).days
        
        if delta == 0:
            return "Hoy"
        elif delta == 1:
            return "Ayer"
        elif delta < 7:
            return f"Hace {delta} días"
        elif delta < 30:
            weeks = delta // 7
            return f"Hace {weeks} semana{'s' if weeks > 1 else ''}"
        else:
            return DateHelpers.format_date(d)
