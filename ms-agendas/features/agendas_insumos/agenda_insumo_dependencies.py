from typing import Annotated

from fastapi import Depends

from common.user_identity.user import get_current_user
from common.user_identity.user_schema import CurrentUser
from db.engine import DbSession
from ..agendas.agenda_dependencies import AgendaRepositoryDep
from ..insumos.insumo_dependencies import InsumoRepositoryDep
from .agenda_insumo_repository import AgendaInsumoRepository
from .agenda_insumo_service import AgendaInsumoService


def get_agenda_insumo_repository(session: DbSession) -> AgendaInsumoRepository:
    return AgendaInsumoRepository(session)


AgendaInsumoRepositoryDep = Annotated[AgendaInsumoRepository, Depends(get_agenda_insumo_repository)]


def get_agenda_insumo_service(repository: AgendaInsumoRepositoryDep, agenda_repository: AgendaRepositoryDep, insumo_repository: InsumoRepositoryDep) -> AgendaInsumoService:
    return AgendaInsumoService(repository, agenda_repository, insumo_repository)


AgendaInsumoServiceDep = Annotated[AgendaInsumoService, Depends(get_agenda_insumo_service)]
UserDep = Annotated[CurrentUser, Depends(get_current_user)]