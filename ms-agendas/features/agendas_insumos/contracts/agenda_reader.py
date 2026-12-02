from typing import Protocol
from uuid import UUID

from common.user_identity.user_schema import CurrentUser


class AgendaReader(Protocol):
    def obtener_agenda_autorizada(self, agenda_id: UUID, usuario: CurrentUser) -> object: ...
