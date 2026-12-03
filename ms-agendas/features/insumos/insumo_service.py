from uuid import UUID

from fastapi_pagination import Page

from features.agendas.contracts.insumo_reader import InsumoReader as AgendaInsumoReader
from features.agendas_insumos.contracts.insumo_reader import (
    InsumoReader as AgendaInsumosInsumoReader,
)

from .insumo_model import Insumo
from .insumo_repository import InsumoRepository
from .insumo_schema import InsumoCreate, InsumoResponse, InsumoUpdate
from .exceptions.insumo_no_encontrado import InsumoNoEncontradoException
from .exceptions.insumo_version_conflictiva import InsumoVersionConflictivaException
from .exceptions.stock_insuficiente import StockInsuficiente


class InsumoService(AgendaInsumoReader, AgendaInsumosInsumoReader):
    def __init__(self, repository: InsumoRepository):
        self.repository = repository

    def crear_insumo(self, data: InsumoCreate) -> InsumoResponse:
        insumo = Insumo.model_validate(data)
        creado = self.repository.crear_insumo(insumo)
        return InsumoResponse.model_validate(creado)

    def obtener_insumo(self, insumo_id: UUID) -> Insumo:
        insumo = self.repository.consultar_insumo_id(insumo_id)
        if insumo is None:
            raise InsumoNoEncontradoException(insumo_id)
        return insumo

    def listar_insumos(self, solo_activos: bool = True) -> Page[InsumoResponse]:
        page = self.repository.listar_insumos(solo_activos=solo_activos)
        return Page[InsumoResponse].model_validate(page)

    def consultar_insumo_id(self, insumo_id: UUID) -> InsumoResponse:
        return InsumoResponse.model_validate(self.obtener_insumo(insumo_id))

    def actualizar_insumo(self, insumo_id: UUID, data: InsumoUpdate) -> InsumoResponse:
        insumo = self.obtener_insumo(insumo_id)
        if insumo.version != data.version:
            raise InsumoVersionConflictivaException(insumo_id, data.version, insumo.version)
        cambios = data.model_dump(exclude_unset=True, exclude={"version"})
        for campo, valor in cambios.items():
            setattr(insumo, campo, valor)
        insumo.version += 1
        actualizado = self.repository.actualizar_insumo(insumo)
        return InsumoResponse.model_validate(actualizado)

    def desactivar_insumo(self, insumo_id: UUID) -> InsumoResponse:
        insumo = self.repository.desactivar_insumo(insumo_id)
        if insumo is None:
            raise InsumoNoEncontradoException(insumo_id)
        return InsumoResponse.model_validate(insumo)

    def descontar_stock(self, insumo_id: UUID, cantidad: int) -> None:
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")

        descontado = self.repository.descontar_stock(insumo_id, cantidad)

        if descontado:
            return

        insumo = self.obtener_insumo(insumo_id)

        raise StockInsuficiente(insumo_id, cantidad, insumo.stock)