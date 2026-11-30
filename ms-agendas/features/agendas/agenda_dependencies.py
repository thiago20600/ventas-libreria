from typing import Annotated
from fastapi import Depends
from db.engine import DbSession
from features.tipos_insumos.tipo_insumo_dependencies import TipoInsumoRepositoryDep
from .agenda_repository import AgendaRepository
from .agenda_service import AgendaService

def get_agenda_repository(session: DbSession) -> AgendaRepository:
    return AgendaRepository(session)

AgendaRepositoryDep = Annotated[AgendaRepository, Depends(get_agenda_repository)]

def get_agenda_service(repository: AgendaRepositoryDep, tipo_insumo_repository: TipoInsumoRepositoryDep) -> AgendaService:
    return AgendaService(repository, tipo_insumo_repository)

AgendaServiceDep = Annotated[AgendaService, Depends(get_agenda_service)]