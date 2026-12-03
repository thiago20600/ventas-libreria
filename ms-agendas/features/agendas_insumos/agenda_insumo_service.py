from collections.abc import Sequence
from uuid import UUID

from fastapi_pagination import Page

from common.user_identity.user_schema import CurrentUser
from features.agendas.contracts.agenda_insumo_writer import (
    AgendaInsumoItem,
    AgendaInsumoWriter,
)

from .contracts.agenda_reader import AgendaReader
from .contracts.insumo_contract import InsumoContract
from .agenda_insumo_model import AgendaInsumo
from .agenda_insumo_repository import AgendaInsumoRepository
from .agenda_insumo_schema import AgendaInsumoCreate, AgendaInsumoResponse, AgendaInsumoUpdate
from .exceptions.agenda_insumo_duplicado import AgendaInsumoDuplicadoException
from .exceptions.agenda_insumo_no_encontrado import AgendaInsumoNoEncontradoException


class AgendaInsumoService(AgendaInsumoWriter):
    def __init__(self, repository: AgendaInsumoRepository, agenda_reader: AgendaReader, insumo_service: InsumoContract):
        self.repository = repository
        self.agenda_reader = agenda_reader
        self.insumo_service = insumo_service

    def _obtener_agenda_autorizada(self, agenda_id: UUID, usuario: CurrentUser):
        return self.agenda_reader.consultar_agenda_usuario(agenda_id, usuario)

    def _consultar_link(self, agenda_id: UUID, insumo_id: UUID) -> AgendaInsumo:
        link = self.repository.obtener_link(agenda_id, insumo_id)
        if link is None:
            raise AgendaInsumoNoEncontradoException(agenda_id, insumo_id)
        return link

    def _descontar_stock(self, insumo_id: UUID, cantidad: int) -> None:
        self.insumo_service.descontar_stock(insumo_id, cantidad)

    def _preparar_link(self, agenda_id: UUID, insumo_id: UUID, cantidad: int) -> AgendaInsumo:
        insumo = self.insumo_service.obtener_insumo(insumo_id)

        if self.repository.obtener_link(agenda_id, insumo_id) is not None:
            raise AgendaInsumoDuplicadoException(agenda_id, insumo_id)

        self._descontar_stock(insumo_id, cantidad)

        return AgendaInsumo(
            agenda_id=agenda_id,
            insumo_id=insumo_id,
            cantidad=cantidad,
            precio_historico=insumo.precio_unitario * cantidad,
        )



    def crear_link(self, agenda_id: UUID, insumo_id: UUID, cantidad: int, usuario: CurrentUser) -> AgendaInsumoResponse:
        self._obtener_agenda_autorizada(agenda_id, usuario)

        link = self._preparar_link(agenda_id, insumo_id, cantidad)
        link = self.repository.crear_link(link)

        return AgendaInsumoResponse.model_validate(link)

    def agregar_insumo(self, agenda_id: UUID, insumo_id: UUID, data: AgendaInsumoCreate, usuario: CurrentUser) -> AgendaInsumoResponse:
        return self.crear_link(agenda_id, insumo_id, data.cantidad, usuario)

    def listar_insumos_de_agenda(self, agenda_id: UUID, usuario: CurrentUser) -> Page[AgendaInsumoResponse]:
        self._obtener_agenda_autorizada(agenda_id, usuario)
        page = self.repository.listar_por_agenda(agenda_id)
        return Page[AgendaInsumoResponse].model_validate(page)

    def actualizar_link(self, agenda_id: UUID, insumo_id: UUID, data: AgendaInsumoUpdate, usuario: CurrentUser) -> AgendaInsumoResponse:
        self._obtener_agenda_autorizada(agenda_id, usuario)
        link = self._consultar_link(agenda_id, insumo_id)
        diferencia_cantidad = data.cantidad - link.cantidad
        if diferencia_cantidad > 0:
            self._descontar_stock(insumo_id, diferencia_cantidad)
        elif diferencia_cantidad < 0:
            self.insumo_service.reintegrar_stock(insumo_id, -diferencia_cantidad)
        link.cantidad = data.cantidad
        if data.precio_historico is not None:
            link.precio_historico = data.precio_historico
        link = self.repository.actualizar_link(link)
        return AgendaInsumoResponse.model_validate(link)

    def quitar_insumo(self, agenda_id: UUID, insumo_id: UUID, usuario: CurrentUser) -> None:
        self._obtener_agenda_autorizada(agenda_id, usuario)
        link = self._consultar_link(agenda_id, insumo_id)
        self.insumo_service.reintegrar_stock(insumo_id, link.cantidad)
        self.repository.eliminar_link(link)

    def crear_links(self, agenda_id: UUID, items: Sequence[AgendaInsumoItem], usuario: CurrentUser) -> list[AgendaInsumo]:
        self._obtener_agenda_autorizada(agenda_id, usuario)

        insumo_ids = set()
        for item in items:
            if item.insumo_id in insumo_ids:
                raise AgendaInsumoDuplicadoException(agenda_id, item.insumo_id)
            insumo_ids.add(item.insumo_id)

        links = [self._preparar_link(agenda_id, item.insumo_id, item.cantidad) for item in items]

        return self.repository.crear_links(links)