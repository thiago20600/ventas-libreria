from typing import Annotated

from fastapi import Depends

from db.engine import DbSession
from features.insumos.insumo_dependencies import InsumoServiceDep
from features.tipos_insumos.tipo_insumo_dependencies import TipoInsumoServiceDep

from .agenda_repository import AgendaRepository
from .agenda_service import AgendaService


def get_agenda_repository(session: DbSession) -> AgendaRepository:
    return AgendaRepository(session)


AgendaRepositoryDep = Annotated[AgendaRepository, Depends(get_agenda_repository)]


def get_agenda_service(repository: AgendaRepositoryDep, tipo_insumo_service: TipoInsumoServiceDep, insumo_service: InsumoServiceDep) -> AgendaService:
    return AgendaService(
        repository,
        tipo_insumo_service,
        insumo_service,
    )


AgendaServiceDep = Annotated[AgendaService, Depends(get_agenda_service)]