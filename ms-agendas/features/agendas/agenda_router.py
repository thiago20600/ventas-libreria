from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, status
from fastapi_pagination import Page

from common.security.require_roles import require_roles
from common.user_identity.user import get_current_user
from common.user_identity.user_schema import CurrentUser
from features.agendas_insumos.agenda_insumo_dependencies import AgendaInsumoServiceDep

from .agenda_dependencies import AgendaServiceDep
from .agenda_schema import AgendaCreate, AgendaResponse

UserDep = Annotated[CurrentUser, Depends(get_current_user)]

router = APIRouter(tags=["agendas"], dependencies=[Depends(require_roles("CLIENTE", "VENDEDOR"))])


@router.post("/v1/agenda/", response_model=AgendaResponse, status_code=status.HTTP_201_CREATED)
def crear_agenda(data: AgendaCreate, service: AgendaServiceDep, agenda_insumo_writer: AgendaInsumoServiceDep, usuario: UserDep):
    return service.crear_agenda(data, usuario, agenda_insumo_writer)


@router.get("/v1/agenda/mis-agendas/", response_model=Page[AgendaResponse], status_code=status.HTTP_200_OK)
def listar_mis_agendas(service: AgendaServiceDep, usuario: UserDep):
    return service.listar_mis_agendas(usuario)


@router.get("/v1/agenda/{agenda_id}", response_model=AgendaResponse, status_code=status.HTTP_200_OK)
def consultar_agenda(agenda_id: UUID, service: AgendaServiceDep, usuario: UserDep):
    return service.consultar_agenda_usuario(agenda_id, usuario)