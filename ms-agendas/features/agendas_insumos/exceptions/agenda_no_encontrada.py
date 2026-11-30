from uuid import UUID

from fastapi import status

from common.exceptions.business_exception import BusinessException


class AgendaNoEncontradaException(BusinessException):
    def __init__(self, agenda_id: UUID):
        super().__init__(
            message=f"Agenda {agenda_id} no encontrada",
            status_code=status.HTTP_404_NOT_FOUND,
        )