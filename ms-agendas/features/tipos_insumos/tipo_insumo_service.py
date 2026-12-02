from uuid import UUID

from fastapi_pagination import Page

from features.agendas.contracts.tipo_insumo_reader import TipoInsumoReader

from .tipo_insumo_model import TipoInsumo
from .tipo_insumo_repository import TipoInsumoRepository
from .tipo_insumo_schema import TipoInsumoCreate
from .exceptions.tipo_insumo_no_encontrado import TipoInsumoNoEncontradoException


class TipoInsumoService(TipoInsumoReader):
    def __init__(self, repository: TipoInsumoRepository):
        self.repository = repository

    def crear_tipo_insumo(self, data: TipoInsumoCreate) -> TipoInsumo:
        return self.repository.crear_tipo_insumo(data)

    def listar_tipos_insumos(self) -> Page[TipoInsumo]:
        return self.repository.listar_tipos_insumos()

    def listar_obligatorios(self) -> list[TipoInsumo]:
        return self.repository.listar_obligatorios()

    def consultar_tipo_insumo_id(self, tipo_insumo_id: UUID) -> TipoInsumo:
        tipo_insumo = self.repository.consultar_tipo_insumo_id(tipo_insumo_id)
        if tipo_insumo is None:
            raise TipoInsumoNoEncontradoException(tipo_insumo_id=tipo_insumo_id)
        return tipo_insumo