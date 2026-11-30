from uuid import UUID

from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from sqlmodel import Session, col, select

from features.agendas_insumos.agenda_insumo_model import AgendaInsumo
from features.insumos.insumo_model import Insumo
from .agenda_model import Agenda


class AgendaRepository:
    def __init__(self, session: Session):
        self.session = session

    def consultar_agenda_id(self, agenda_id: UUID) -> Agenda | None:
        return self.session.get(Agenda, agenda_id)

    def listar_por_creador(self, creador_id: UUID) -> Page[Agenda]:
        query = select(Agenda).where(col(Agenda.creador_id) == creador_id)
        return paginate(self.session, query)

    def listar_links_por_agenda(self, agenda_id: UUID) -> list[AgendaInsumo]:
        query = select(AgendaInsumo).where(col(AgendaInsumo.agenda_id) == agenda_id)
        return list(self.session.exec(query).all())

    def listar_links_por_agendas(self, agenda_ids: list[UUID]) -> list[AgendaInsumo]:
        if not agenda_ids:
            return []
        query = select(AgendaInsumo).where(col(AgendaInsumo.agenda_id).in_(agenda_ids))
        return list(self.session.exec(query).all())

    def obtener_insumo(self, insumo_id: UUID) -> Insumo | None:
        return self.session.get(Insumo, insumo_id)

    def crear_agenda(self, agenda: Agenda) -> Agenda:
        self.session.add(agenda)
        self.session.flush()
        return agenda

    def agregar_link(self, link: AgendaInsumo) -> AgendaInsumo:
        self.session.add(link)
        self.session.flush()
        return link

    def commit(self) -> None:
        self.session.commit()

    def rollback(self) -> None:
        self.session.rollback()