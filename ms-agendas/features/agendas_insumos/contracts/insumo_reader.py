from decimal import Decimal
from typing import Protocol
from uuid import UUID


class InsumoDetails(Protocol):
    precio_unitario: Decimal


class InsumoReader(Protocol):
    def obtener_insumo(self, insumo_id: UUID) -> InsumoDetails: ...
