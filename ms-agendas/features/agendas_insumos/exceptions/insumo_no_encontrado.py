from uuid import UUID

from fastapi import status

from common.exceptions.business_exception import BusinessException


class InsumoNoEncontradoException(BusinessException):
    def __init__(self, insumo_id: UUID):
        super().__init__(
            message=f"Insumo {insumo_id} no encontrado",
            status_code=status.HTTP_404_NOT_FOUND,
        )