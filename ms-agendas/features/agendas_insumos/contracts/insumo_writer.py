from typing import Protocol
from uuid import UUID


class InsumoWriter(Protocol):
    def descontar_stock(self, insumo_id: UUID, cantidad: int) -> None: ...

    def reintegrar_stock(self, insumo_id: UUID, cantidad: int) -> None: ...