from contextlib import asynccontextmanager

from common.exceptions.business_exception import BusinessException
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlmodel import SQLModel
from features.tipos_insumos.tipo_insumo_router import router as tipo_insumo_router
from features.insumos.insumo_router import router as insumo_router
from features.agendas.agenda_router import router as agenda_router
from features.agendas_insumos.agenda_insumo_router import router as agenda_insumo_router
from fastapi_pagination import add_pagination
from features.insumos.insumo_model import Insumo
from features.tipos_insumos.tipo_insumo_model import TipoInsumo
from features.agendas_insumos.agenda_insumo_model import AgendaInsumo
from features.agendas.agenda_model import Agenda
from db.engine import engine
from config.middleware import RootPathMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield




app = FastAPI(debug=True, lifespan=lifespan)


@app.exception_handler(BusinessException)
async def business_exception_handler(request: Request, exc: BusinessException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message},
    )

add_pagination(app)

app.add_middleware(RootPathMiddleware)
app.include_router(tipo_insumo_router)
app.include_router(insumo_router)
app.include_router(agenda_insumo_router)
app.include_router(agenda_router)

