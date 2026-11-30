from fastapi import status
from common.exceptions.business_exception import BusinessException

class TipoInsumoObligatorioFaltanteException(BusinessException):
    def __init__(self, nombre_tipo: str):
        super().__init__(message=f"Falta un insumo del tipo obligatorio '{nombre_tipo}'", status_code=status.HTTP_422_UNPROCESSABLE_ENTITY)