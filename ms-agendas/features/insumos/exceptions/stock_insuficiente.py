from uuid import UUID

from fastapi import status

from common.exceptions.business_exception import BusinessException


class StockInsuficiente(BusinessException):
    def __init__(self, insumo_id: UUID, cantidad_solicitada: int, stock_disponible: int):
        super().__init__(
            message=(
                f"Stock insuficiente para el insumo {insumo_id}: "
                f"solicitado {cantidad_solicitada}, disponible {stock_disponible}"
            ),
            status_code=status.HTTP_409_CONFLICT,
        )