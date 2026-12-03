from uuid import UUID

from fastapi import APIRouter, Depends, status
from fastapi_pagination import Page

from common.security.require_roles import require_roles
from .insumo_dependencies import InsumoServiceDep
from .insumo_schema import InsumoCreate, InsumoResponse, InsumoUpdate

router = APIRouter(
    tags=["insumos"],
    prefix="/v1/insumo",
    dependencies=[Depends(require_roles("VENDEDOR"))],
)


@router.post("/", response_model=InsumoResponse, status_code=status.HTTP_201_CREATED)
def crear_insumo(insumo: InsumoCreate, service: InsumoServiceDep):
    return service.crear_insumo(insumo)


@router.get("/", response_model=Page[InsumoResponse], status_code=status.HTTP_200_OK)
def listar_insumos(service: InsumoServiceDep, solo_activos: bool = True):
    return service.listar_insumos(solo_activos=solo_activos)


@router.get("/{insumo_id}", response_model=InsumoResponse, status_code=status.HTTP_200_OK)
def consultar_insumo_id(insumo_id: UUID, service: InsumoServiceDep):
    return service.consultar_insumo_id(insumo_id)


@router.patch("/{insumo_id}", response_model=InsumoResponse, status_code=status.HTTP_200_OK)
def actualizar_insumo(insumo_id: UUID, data: InsumoUpdate, service: InsumoServiceDep):
    return service.actualizar_insumo(insumo_id, data)


@router.patch("/{insumo_id}/desactivar", response_model=InsumoResponse, status_code=status.HTTP_200_OK)
def desactivar_insumo(insumo_id: UUID, service: InsumoServiceDep):
    return service.desactivar_insumo(insumo_id)