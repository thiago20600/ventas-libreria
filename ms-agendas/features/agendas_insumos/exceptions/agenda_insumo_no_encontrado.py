from uuid import UUID

from fastapi import status

from common.exceptions.business_exception import BusinessException


class AgendaInsumoNoEncontradoException(BusinessException):
    def __init__(self, agenda_id: UUID, insumo_id: UUID):
        super().__init__(
            message=f"El insumo {insumo_id} no está asociado a la agenda {agenda_id}",
            status_code=status.HTTP_404_NOT_FOUND,
        )