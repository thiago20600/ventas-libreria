from uuid import UUID

from fastapi_pagination import Page

from common.user_identity.user_schema import CurrentUser
from features.agendas.agenda_repository import AgendaRepository
from features.insumos.insumo_repository import InsumoRepository
from .agenda_insumo_model import AgendaInsumo
from .agenda_insumo_repository import AgendaInsumoRepository
from .agenda_insumo_schema import AgendaInsumoCreate, AgendaInsumoResponse, AgendaInsumoUpdate
from .exceptions.agenda_no_autorizada import AgendaNoAutorizadaException
from .exceptions.agenda_no_encontrada import AgendaNoEncontradaException
from .exceptions.agenda_insumo_duplicado import AgendaInsumoDuplicadoException
from .exceptions.agenda_insumo_no_encontrado import AgendaInsumoNoEncontradoException
from .exceptions.insumo_no_encontrado import InsumoNoEncontradoException


class AgendaInsumoService:
    def __init__(self, repository: AgendaInsumoRepository, agenda_repository: AgendaRepository, insumo_repository: InsumoRepository):
        self.repository = repository
        self.agenda_repository = agenda_repository
        self.insumo_repository = insumo_repository

    def _obtener_agenda_autorizada(self, agenda_id: UUID, usuario: CurrentUser):
        agenda = self.agenda_repository.consultar_agenda_id(agenda_id)
        if agenda is None:
            raise AgendaNoEncontradaException(agenda_id)
        if str(agenda.creador_id) != usuario.id:
            raise AgendaNoAutorizadaException(agenda_id)
        return agenda



    def agregar_insumo(self, agenda_id: UUID, insumo_id: UUID, data: AgendaInsumoCreate, usuario: CurrentUser) -> AgendaInsumoResponse:
        self._obtener_agenda_autorizada(agenda_id, usuario)
        insumo = self.insumo_repository.consultar_insumo_id(insumo_id)
        if insumo is None:
            raise InsumoNoEncontradoException(insumo_id)
        if self.repository.obtener_link(agenda_id, insumo_id) is not None:
            raise AgendaInsumoDuplicadoException(agenda_id, insumo_id)
        precio = data.precio_historico
        if precio is None:
            precio = insumo.precio_unitario
        link = AgendaInsumo(agenda_id=agenda_id, insumo_id=insumo_id, cantidad=data.cantidad, precio_historico=precio)
        link = self.repository.crear_link(link)
        return AgendaInsumoResponse.model_validate(link)



    def listar_insumos_de_agenda(self, agenda_id: UUID, usuario: CurrentUser) -> Page[AgendaInsumoResponse]:
        self._obtener_agenda_autorizada(agenda_id, usuario)
        page = self.repository.listar_por_agenda(agenda_id)
        return Page[AgendaInsumoResponse].model_validate(page)



    def actualizar_link(self, agenda_id: UUID, insumo_id: UUID, data: AgendaInsumoUpdate, usuario: CurrentUser) -> AgendaInsumoResponse:
        self._obtener_agenda_autorizada(agenda_id, usuario)
        link = self.repository.obtener_link(agenda_id, insumo_id)
        if link is None:
            raise AgendaInsumoNoEncontradoException(agenda_id, insumo_id)
        link.cantidad = data.cantidad
        if data.precio_historico is not None:
            link.precio_historico = data.precio_historico
        link = self.repository.actualizar_link(link)
        return AgendaInsumoResponse.model_validate(link)



    def quitar_insumo(self, agenda_id: UUID, insumo_id: UUID, usuario: CurrentUser) -> None:
        self._obtener_agenda_autorizada(agenda_id, usuario)
        link = self.repository.obtener_link(agenda_id, insumo_id)
        if link is None:
            raise AgendaInsumoNoEncontradoException(agenda_id, insumo_id)
        self.repository.eliminar_link(link)