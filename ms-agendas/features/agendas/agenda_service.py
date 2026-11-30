from uuid import UUID

from fastapi_pagination import Page

from common.user_identity.user_schema import CurrentUser
from features.agendas_insumos.agenda_insumo_model import AgendaInsumo
from .agenda_model import Agenda
from .agenda_repository import AgendaRepository
from .agenda_schema import AgendaCreate, AgendaInsumoItem, AgendaResponse
from .exceptions.agenda_no_autorizada import AgendaNoAutorizadaException
from .exceptions.agenda_no_encontrada import AgendaNoEncontradaException
from .exceptions.insumo_no_encontrado import InsumoNoEncontradoException


class AgendaService:
    def __init__(self, repository: AgendaRepository):
        self.repository = repository

    def _link_a_item(self, link: AgendaInsumo) -> AgendaInsumoItem:
        return AgendaInsumoItem(insumo_id=link.insumo_id, cantidad=link.cantidad, precio_historico=link.precio_historico)

    def crear_agenda(self, data: AgendaCreate, usuario: CurrentUser) -> AgendaResponse:
        try:
            agenda = Agenda(creador_id=UUID(usuario.id))
            agenda = self.repository.crear_agenda(agenda)
            items: list[AgendaInsumoItem] = []
            for item in data.insumos:
                insumo = self.repository.obtener_insumo(item.insumo_id)
                if insumo is None:
                    raise InsumoNoEncontradoException(item.insumo_id)
                precio = item.precio_historico if item.precio_historico is not None else insumo.precio_unitario
                link = AgendaInsumo(agenda_id=agenda.id, insumo_id=item.insumo_id, cantidad=item.cantidad, precio_historico=precio)
                self.repository.agregar_link(link)
                items.append(self._link_a_item(link))
            self.repository.commit()
            return AgendaResponse(id=agenda.id, creador_id=agenda.creador_id, fecha_creacion=agenda.fecha_creacion, insumos=items)
        except Exception:
            self.repository.rollback()
            raise

    def listar_mis_agendas(self, usuario: CurrentUser) -> Page[AgendaResponse]:
        page = self.repository.listar_por_creador(UUID(usuario.id))
        links = self.repository.listar_links_por_agendas([a.id for a in page.items])
        links_por_agenda: dict[UUID, list[AgendaInsumoItem]] = {}
        for link in links:
            links_por_agenda.setdefault(link.agenda_id, []).append(self._link_a_item(link))
        items = [AgendaResponse(id=a.id, creador_id=a.creador_id, fecha_creacion=a.fecha_creacion, insumos=links_por_agenda.get(a.id, [])) for a in page.items]
        return Page[AgendaResponse](items=items, total=page.total, page=page.page, size=page.size, pages=page.pages)

    def consultar_agenda(self, agenda_id: UUID, usuario: CurrentUser) -> AgendaResponse:
        agenda = self.repository.consultar_agenda_id(agenda_id)
        if agenda is None:
            raise AgendaNoEncontradaException(agenda_id)
        if str(agenda.creador_id) != usuario.id:
            raise AgendaNoAutorizadaException(agenda_id)
        links = self.repository.listar_links_por_agenda(agenda_id)
        items = [self._link_a_item(link) for link in links]
        return AgendaResponse(id=agenda.id, creador_id=agenda.creador_id, fecha_creacion=agenda.fecha_creacion, insumos=items)