from collections.abc import Sequence
from typing import Protocol
from uuid import UUID

from common.user_identity.user_schema import CurrentUser


class AgendaInsumoItem(Protocol):
    insumo_id: UUID
    cantidad: int


class AgendaInsumoWriter(Protocol):
    def crear_links(self, agenda_id: UUID, items: Sequence[AgendaInsumoItem], usuario: CurrentUser) -> object: ...
