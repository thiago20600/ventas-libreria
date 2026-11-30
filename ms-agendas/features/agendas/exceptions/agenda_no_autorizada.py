from uuid import UUID

from fastapi import status

from common.exceptions.business_exception import BusinessException


class AgendaNoAutorizadaException(BusinessException):
    def __init__(self, agenda_id: UUID):
        super().__init__(message=f"No tienes permiso sobre la agenda {agenda_id}", status_code=status.HTTP_403_FORBIDDEN)