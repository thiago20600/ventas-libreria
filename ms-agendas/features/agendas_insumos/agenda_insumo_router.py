from uuid import UUID

from fastapi import APIRouter, Depends, status
from fastapi_pagination import Page

from common.security.require_roles import require_roles
from .agenda_insumo_dependencies import AgendaInsumoServiceDep, UserDep
from .agenda_insumo_schema import AgendaInsumoCreate, AgendaInsumoResponse, AgendaInsumoUpdate

router = APIRouter(tags=["agendas-insumos"], dependencies=[Depends(require_roles("VENDEDOR"))])


@router.post("/v1/agenda/{agenda_id}/insumo/{insumo_id}", response_model=AgendaInsumoResponse, status_code=status.HTTP_201_CREATED)
def agregar_insumo(agenda_id: UUID, insumo_id: UUID, data: AgendaInsumoCreate, service: AgendaInsumoServiceDep, usuario: UserDep):
    return service.agregar_insumo(agenda_id, insumo_id, data, usuario)


@router.get("/v1/agenda/{agenda_id}/insumo/", response_model=Page[AgendaInsumoResponse], status_code=status.HTTP_200_OK)
def listar_insumos_de_agenda(agenda_id: UUID, service: AgendaInsumoServiceDep, usuario: UserDep):
    return service.listar_insumos_de_agenda(agenda_id, usuario)


@router.patch("/v1/agenda/{agenda_id}/insumo/{insumo_id}", response_model=AgendaInsumoResponse, status_code=status.HTTP_200_OK)
def actualizar_link(agenda_id: UUID, insumo_id: UUID, data: AgendaInsumoUpdate, service: AgendaInsumoServiceDep, usuario: UserDep):
    return service.actualizar_link(agenda_id, insumo_id, data, usuario)


@router.delete("/v1/agenda/{agenda_id}/insumo/{insumo_id}", status_code=status.HTTP_204_NO_CONTENT)
def quitar_insumo(agenda_id: UUID, insumo_id: UUID, service: AgendaInsumoServiceDep, usuario: UserDep):
    service.quitar_insumo(agenda_id, insumo_id, usuario)