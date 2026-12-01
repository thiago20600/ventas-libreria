from uuid import UUID

from fastapi_pagination import Page

from common.user_identity.user_schema import CurrentUser
from features.agendas_insumos.agenda_insumo_model import AgendaInsumo
from features.tipos_insumos.tipo_insumo_service import TipoInsumoService
from features.insumos.insumo_service import InsumoService
from features.agendas_insumos.agenda_insumo_service import AgendaInsumoService
from .agenda_model import Agenda
from .agenda_repository import AgendaRepository
from .agenda_schema import AgendaCreate
from .exceptions.agenda_no_autorizada import AgendaNoAutorizadaException
from .exceptions.agenda_no_encontrada import AgendaNoEncontradaException
from .exceptions.insumo_no_encontrado import InsumoNoEncontradoException
from .exceptions.stock_insuficiente import StockInsuficiente
from .exceptions.tipo_insumo_obligatorio_faltante import TipoInsumoObligatorioFaltanteException


class AgendaService:
    def __init__(self, repository: AgendaRepository, tipo_insumo_service: TipoInsumoService, insumo_service: InsumoService, agenda_insumo_service: AgendaInsumoService):
        self.repository = repository
        self.tipo_insumo_service = tipo_insumo_service
        self.insumo_service = insumo_service
        self.agenda_insumo_service = agenda_insumo_service



    def crear_agenda(self, data: AgendaCreate, usuario: CurrentUser) -> Agenda:
        tipos_presentes = set()
        for item in data.insumos:
            insumo = self.insumo_service.obtener_insumo(item.insumo_id)
            if item.cantidad > insumo.stock:
                raise StockInsuficiente(item.insumo_id, item.cantidad, insumo.stock)
            tipos_presentes.add(insumo.tipo_insumo_id)

        for tipo in self.tipo_insumo_service.listar_obligatorios():
            if tipo.id not in tipos_presentes:
                raise TipoInsumoObligatorioFaltanteException(tipo.nombre)

        try:
            agenda = self.repository.crear_agenda(Agenda(creador_id=UUID(usuario.id)))
            self.agenda_insumo_service.crear_links(agenda.id, data.insumos, usuario)
            self.repository.commit()
            return agenda
        except Exception:
            self.repository.rollback()
            raise



    def listar_mis_agendas(self, usuario: CurrentUser) -> Page[Agenda]:
        return self.repository.listar_por_creador(UUID(usuario.id))



    def consultar_agenda(self, agenda_id: UUID, usuario: CurrentUser) -> Agenda:
        return self.obtener_agenda_autorizada(agenda_id, usuario)



    def obtener_agenda_autorizada(self, agenda_id: UUID, usuario: CurrentUser) -> Agenda:
        agenda = self.repository.consultar_agenda_id(agenda_id)
        if agenda is None:
            raise AgendaNoEncontradaException(agenda_id)
        if str(agenda.creador_id) != usuario.id:
            raise AgendaNoAutorizadaException(agenda_id)
        return agenda