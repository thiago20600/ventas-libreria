from collections.abc import Sequence
from typing import Protocol
from uuid import UUID


class TipoInsumoDetails(Protocol):
    id: UUID
    nombre: str


class TipoInsumoReader(Protocol):
    def listar_obligatorios(self) -> Sequence[TipoInsumoDetails]: ...
