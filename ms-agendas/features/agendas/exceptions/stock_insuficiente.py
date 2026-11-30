
from fastapi import status

from common.exceptions.business_exception import BusinessException

class StockInsuficiente(BusinessException):
    def __init__(self, insumo_id, solicitado, disponible):
        super().__init__(message=f"Stock insuficiente para insumo {insumo_id}: solicitado {solicitado}, disponible {disponible}", status_code=status.HTTP_409_CONFLICT)