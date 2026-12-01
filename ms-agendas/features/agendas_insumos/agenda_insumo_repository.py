from uuid import UUID

from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from sqlmodel import Session, select

from .agenda_insumo_model import AgendaInsumo


class AgendaInsumoRepository:
    def __init__(self, session: Session):
        self.session = session

    def obtener_link(self, agenda_id: UUID, insumo_id: UUID) -> AgendaInsumo | None:
        return self.session.get(AgendaInsumo, (agenda_id, insumo_id))

    def listar_por_agenda(self, agenda_id: UUID) -> Page[AgendaInsumo]:
        query = select(AgendaInsumo).where(AgendaInsumo.agenda_id == agenda_id)
        return paginate(self.session, query)

    def listar_por_insumo(self, insumo_id: UUID) -> Page[AgendaInsumo]:
        query = select(AgendaInsumo).where(AgendaInsumo.insumo_id == insumo_id)
        return paginate(self.session, query)

    def crear_link(self, link: AgendaInsumo) -> AgendaInsumo:
        self.session.add(link)
        self.session.commit()
        self.session.refresh(link)
        return link

    def actualizar_link(self, link: AgendaInsumo) -> AgendaInsumo:
        self.session.add(link)
        self.session.commit()
        self.session.refresh(link)
        return link

    def eliminar_link(self, link: AgendaInsumo) -> None:
        self.session.delete(link)
        self.session.commit()


    def crear_links(self, links: list[AgendaInsumo]) -> list[AgendaInsumo]:
        self.session.add_all(links)
        self.session.flush()
        return links