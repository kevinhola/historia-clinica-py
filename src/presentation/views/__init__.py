"""
Vistas de la aplicación
"""

from .auth.login_view import LoginView
from .dashboard.dashboard_view import DashboardView
from .patients.patients_view import PatientsView
from .histories.histories_view import HistoriesView
from .users.users_view import UsersView

__all__ = [
    'LoginView',
    'DashboardView',
    'PatientsView',
    'HistoriesView',
    'UsersView',
]
