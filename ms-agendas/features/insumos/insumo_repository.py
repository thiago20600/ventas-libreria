from uuid import UUID

from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from sqlmodel import Session, asc, col, select, update

from .insumo_model import Insumo


class InsumoRepository:
    def __init__(self, session: Session):
        self.session = session

    def crear_insumo(self, insumo: Insumo) -> Insumo:
        self.session.add(insumo)
        self.session.commit()
        self.session.refresh(insumo)
        return insumo

    def listar_insumos(self, solo_activos: bool = True) -> Page[Insumo]:
        query = select(Insumo)
        if solo_activos:
            query = query.where(Insumo.activo == True)
        query = query.order_by(asc(Insumo.id))
        return paginate(self.session, query)

    def consultar_insumo_id(self, insumo_id: UUID) -> Insumo | None:
        return self.session.get(Insumo, insumo_id)

    def actualizar_insumo(self, insumo: Insumo) -> Insumo:
        self.session.add(insumo)
        self.session.commit()
        self.session.refresh(insumo)
        return insumo

    def desactivar_insumo(self, insumo_id: UUID) -> Insumo | None:
        insumo = self.session.get(Insumo, insumo_id)
        if insumo is None:
            return None
        insumo.activo = False
        self.session.add(insumo)
        self.session.commit()
        self.session.refresh(insumo)
        return insumo


    def descontar_stock(self, insumo_id: UUID, cantidad: int) -> bool:
        query = (
            update(Insumo)
            .where(col(Insumo.id) == insumo_id, col(Insumo.stock) >= cantidad)
            .values(stock=Insumo.stock - cantidad)
        )

        result = self.session.exec(query)
        return result.rowcount > 0