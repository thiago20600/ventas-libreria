from uuid import UUID

from fastapi import status

from common.exceptions.business_exception import BusinessException


class InsumoVersionConflictivaException(BusinessException):
    def __init__(self, insumo_id: UUID, version_esperada: int, version_actual: int):
        super().__init__(
            message=(
                f"Conflicto de versión en insumo {insumo_id}: "
                f"esperada {version_esperada}, actual {version_actual}"
            ),
            status_code=status.HTTP_409_CONFLICT,
        )