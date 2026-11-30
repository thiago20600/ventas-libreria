from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import Field
from sqlmodel import SQLModel


class AgendaInsumoItem(SQLModel):
    insumo_id: UUID
    cantidad: int = Field(gt=0)
    precio_historico: Decimal | None = Field(default=None, max_digits=10, decimal_places=2, ge=0)


class AgendaCreate(SQLModel):
    insumos: list[AgendaInsumoItem] = Field(default_factory=list)


class AgendaResponse(SQLModel):
    id: UUID
    creador_id: UUID
    fecha_creacion: datetime
    insumos: list[AgendaInsumoItem] = Field(default_factory=list)