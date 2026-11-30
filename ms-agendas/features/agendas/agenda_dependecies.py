from typing import Annotated

from fastapi import Depends

from db.engine import DbSession
from .agenda_repository import AgendaRepository
from .agenda_service import AgendaService


def get_agenda_repository(session: DbSession) -> AgendaRepository:
    return AgendaRepository(session)


AgendaRepositoryDep = Annotated[AgendaRepository, Depends(get_agenda_repository)]


def get_agenda_service(repository: AgendaRepositoryDep) -> AgendaService:
    return AgendaService(repository)


AgendaServiceDep = Annotated[AgendaService, Depends(get_agenda_service)]