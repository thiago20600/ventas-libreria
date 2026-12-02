from typing import Annotated

from fastapi import Depends

from common.user_identity.user import get_current_user
from common.user_identity.user_schema import CurrentUser
from db.engine import DbSession

from features.agendas.agenda_dependencies import AgendaServiceDep
from features.insumos.insumo_dependencies import InsumoServiceDep

from .agenda_insumo_repository import AgendaInsumoRepository
from .agenda_insumo_service import AgendaInsumoService


def get_agenda_insumo_repository(session: DbSession) -> AgendaInsumoRepository:
    return AgendaInsumoRepository(session)


AgendaInsumoRepositoryDep = Annotated[AgendaInsumoRepository, Depends(get_agenda_insumo_repository)]


def get_agenda_insumo_service(repository: AgendaInsumoRepositoryDep, agenda_reader: AgendaServiceDep, insumo_service: InsumoServiceDep) -> AgendaInsumoService:
    return AgendaInsumoService(repository, agenda_reader, insumo_service)


AgendaInsumoServiceDep = Annotated[AgendaInsumoService, Depends(get_agenda_insumo_service)]
UserDep = Annotated[CurrentUser, Depends(get_current_user)]