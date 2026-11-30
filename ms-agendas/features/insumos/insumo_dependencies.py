from typing import Annotated

from fastapi import Depends

from db.engine import DbSession
from .insumo_repository import InsumoRepository
from .insumo_service import InsumoService


def get_insumo_repository(session: DbSession) -> InsumoRepository:
    return InsumoRepository(session)


InsumoRepositoryDep = Annotated[InsumoRepository, Depends(get_insumo_repository)]


def get_insumo_service(repository: InsumoRepositoryDep) -> InsumoService:
    return InsumoService(repository)


InsumoServiceDep = Annotated[InsumoService, Depends(get_insumo_service)]