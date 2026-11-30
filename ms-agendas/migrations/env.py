from logging.config import fileConfig
import os

from sqlalchemy import engine_from_config, pool
from alembic import context
from sqlmodel import SQLModel

from features.tipos_insumos.tipo_insumo_model import TipoInsumo
from features.insumos.insumo_model import Insumo
from features.agendas.agenda_model import Agenda
from features.agendas_insumos.agenda_insumo_model import AgendaInsumo

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

db_url = os.getenv("DB_URL")
if not db_url:
    raise RuntimeError("Falta DB_URL en el entorno")
config.set_main_option("sqlalchemy.url", db_url)

target_metadata = SQLModel.metadata


def render_item(type_, obj, autogen_context):
    """Renderiza tipos de SQLModel como tipos de SQLAlchemy."""
    if type_ == "type" and obj.__class__.__module__.startswith("sqlmodel"):
        if "DateTime" in obj.__class__.__name__:
            return "sa.DateTime(timezone=True)"
        if "AutoString" in obj.__class__.__name__ or "String" in obj.__class__.__name__:
            return "sa.String()"
        if "GUID" in obj.__class__.__name__:
            return "sa.Uuid()"
        return "sa.Text()"
    return False


def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        render_item=render_item,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
            render_item=render_item,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()