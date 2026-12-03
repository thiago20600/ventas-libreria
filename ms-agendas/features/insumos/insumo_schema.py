from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import Field, MISSING
from sqlmodel import SQLModel


class InsumoCreate(SQLModel):
    nombre: str = Field(min_length=2, max_length=300)
    tipo_insumo_id: UUID
    descripcion: str | None = Field(default=None, min_length=2, max_length=700)
    imagen: list[str] | None = None
    stock: int = Field(ge=0)
    precio_unitario: Decimal = Field(max_digits=10, decimal_places=2, ge=0)      


class InsumoResponse(SQLModel):
    id: UUID
    nombre: str
    tipo_insumo_id: UUID
    descripcion: str | None
    imagen: list[str] | None
    stock: int
    precio_unitario: Decimal
    fecha_creacion: datetime
    activo: bool               
    version: int


class InsumoUpdate(SQLModel):
    version: int = Field(ge=1)         
    nombre: str | MISSING = Field(default=MISSING, min_length=2, max_length=300)
    tipo_insumo_id: UUID | MISSING = MISSING
    descripcion: str | None = Field(default=None, min_length=2, max_length=700)
    imagen: list[str] | None = None
    stock: int | MISSING = Field(default=MISSING, ge=0)
    precio_unitario: Decimal | MISSING = Field(default=MISSING, max_digits=10, decimal_places=2, ge=0)
    activo: bool | MISSING = MISSING