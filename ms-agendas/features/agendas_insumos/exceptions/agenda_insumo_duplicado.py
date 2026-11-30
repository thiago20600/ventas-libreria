from uuid import UUID

from fastapi import status

from common.exceptions.business_exception import BusinessException


class AgendaInsumoDuplicadoException(BusinessException):
    def __init__(self, agenda_id: UUID, insumo_id: UUID):
        super().__init__(
            message=f"El insumo {insumo_id} ya está asociado a la agenda {agenda_id}",
            status_code=status.HTTP_409_CONFLICT,
        )