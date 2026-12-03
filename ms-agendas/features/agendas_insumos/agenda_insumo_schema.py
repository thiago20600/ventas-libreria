from decimal import Decimal
from uuid import UUID

from pydantic import Field
from sqlmodel import SQLModel


class AgendaInsumoCreate(SQLModel):
    class Config:
        extra = "forbid"

    cantidad: int = Field(gt=0)


class AgendaInsumoUpdate(SQLModel):
    cantidad: int = Field(gt=0)
    precio_historico: Decimal | None = Field(default=None, max_digits=10, decimal_places=2, ge=0)


class AgendaInsumoResponse(SQLModel):
    agenda_id: UUID
    insumo_id: UUID
    cantidad: int
    precio_historico: Decimal
