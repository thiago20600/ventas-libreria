from uuid import UUID

from fastapi_pagination import Page

from common.user_identity.user_schema import CurrentUser
from features.agendas_insumos.agenda_insumo_model import AgendaInsumo
from features.tipos_insumos.tipo_insumo_repository import TipoInsumoRepository
from .agenda_model import Agenda
from .agenda_repository import AgendaRepository
from .agenda_schema import AgendaCreate, AgendaInsumoItemResponse, AgendaResponse
from .exceptions.agenda_no_autorizada import AgendaNoAutorizadaException
from .exceptions.agenda_no_encontrada import AgendaNoEncontradaException
from .exceptions.insumo_no_encontrado import InsumoNoEncontradoException
from .exceptions.stock_insuficiente import StockInsuficiente
from .exceptions.tipo_insumo_obligatorio_faltante import TipoInsumoObligatorioFaltanteException


class AgendaService:
    def __init__(self, repository: AgendaRepository, tipo_insumo_repository: TipoInsumoRepository):
        self.repository = repository
        self.tipo_insumo_repository = tipo_insumo_repository



    def _link_a_item(self, link: AgendaInsumo) -> AgendaInsumoItemResponse:
        return AgendaInsumoItemResponse(insumo_id=link.insumo_id, cantidad=link.cantidad, precio_historico=link.precio_historico)



    def crear_agenda(self, data: AgendaCreate, usuario: CurrentUser) -> AgendaResponse:
        try:
            insumos = []
            tipos_presentes = set()
            for item in data.insumos:
                insumo = self.repository.obtener_insumo(item.insumo_id)
                if insumo is None:
                    raise InsumoNoEncontradoException(item.insumo_id)
                if item.cantidad > insumo.stock:
                    raise StockInsuficiente(item.insumo_id, item.cantidad, insumo.stock)
                insumos.append((item, insumo))
                tipos_presentes.add(insumo.tipo_insumo_id)

            for tipo in self.tipo_insumo_repository.listar_obligatorios():
                if tipo.id not in tipos_presentes:
                    raise TipoInsumoObligatorioFaltanteException(tipo.nombre)

            agenda = self.repository.crear_agenda(Agenda(creador_id=UUID(usuario.id)))
            items = []
            for item, insumo in insumos:
                link = AgendaInsumo(agenda_id=agenda.id, insumo_id=item.insumo_id, cantidad=item.cantidad, precio_historico=insumo.precio_unitario * item.cantidad)
                self.repository.agregar_link(link)
                items.append(self._link_a_item(link))
            self.repository.commit()
            return AgendaResponse(id=agenda.id, creador_id=agenda.creador_id, fecha_creacion=agenda.fecha_creacion, insumos=items)
        except Exception:
            self.repository.rollback()
            raise


    def listar_mis_agendas(self, usuario: CurrentUser) -> Page[AgendaResponse]:
        page = self.repository.listar_por_creador(UUID(usuario.id))
        items = []
        for agenda in page.items:
            links = self.repository.listar_links_por_agenda(agenda.id)
            items.append(AgendaResponse(id=agenda.id, creador_id=agenda.creador_id, fecha_creacion=agenda.fecha_creacion, insumos=[self._link_a_item(link) for link in links]))
        return Page[AgendaResponse](items=items, total=page.total, page=page.page, size=page.size, pages=page.pages)



    def consultar_agenda(self, agenda_id: UUID, usuario: CurrentUser) -> AgendaResponse:
        agenda = self.repository.consultar_agenda_id(agenda_id)
        if agenda is None:
            raise AgendaNoEncontradaException(agenda_id)
        if str(agenda.creador_id) != usuario.id:
            raise AgendaNoAutorizadaException(agenda_id)
        links = self.repository.listar_links_por_agenda(agenda_id)
        return AgendaResponse(id=agenda.id, creador_id=agenda.creador_id, fecha_creacion=agenda.fecha_creacion, insumos=[self._link_a_item(link) for link in links])