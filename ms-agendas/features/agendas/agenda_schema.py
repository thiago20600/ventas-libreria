from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import Field
from sqlmodel import SQLModel


class AgendaInsumoItemResponse(SQLModel):
    insumo_id: UUID
    cantidad: int = Field(gt=0)
    precio_historico: Decimal | None = Field(default=None, max_digits=10, decimal_places=2, ge=0)


class AgendaInsumoItemCreate(SQLModel):
    insumo_id: UUID
    cantidad: int = Field(gt=0)


class AgendaCreate(SQLModel):
    insumos: list[AgendaInsumoItemCreate] = Field(default_factory=list)

class AgendaResponse(SQLModel):
    id: UUID
    creador_id: UUID
    fecha_creacion: datetime
    insumos: list[AgendaInsumoItemResponse] = Field(default_factory=list, validation_alias="agenda_insumos")