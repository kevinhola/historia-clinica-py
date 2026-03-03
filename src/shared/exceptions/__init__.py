"""
Excepciones personalizadas del sistema
"""

from .domain_exceptions import (
    DomainException,
    ValidationException,
    EntityNotFoundException,
    DuplicateEntityException
)

from .application_exceptions import (
    ApplicationException,
    AuthenticationException,
    AuthorizationException,
    UseCaseException
)

from .infrastructure_exceptions import (
    InfrastructureException,
    DatabaseException,
    NetworkException,
    ExternalServiceException
)

__all__ = [
    'DomainException',
    'ValidationException',
    'EntityNotFoundException',
    'DuplicateEntityException',
    'ApplicationException',
    'AuthenticationException',
    'AuthorizationException',
    'UseCaseException',
    'InfrastructureException',
    'DatabaseException',
    'NetworkException',
    'ExternalServiceException',
]
