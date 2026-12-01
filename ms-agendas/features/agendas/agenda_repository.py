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

    def crear_agenda(self, agenda: Agenda) -> Agenda:
        self.session.add(agenda)
        self.session.flush()
        return agenda

    def commit(self) -> None:
        self.session.commit()

    def rollback(self) -> None:
        self.session.rollback()