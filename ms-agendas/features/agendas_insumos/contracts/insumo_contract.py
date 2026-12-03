from typing import Protocol
from .insumo_writer import InsumoWriter
from .insumo_reader import InsumoReader

class InsumoContract(InsumoReader, InsumoWriter, Protocol):
    pass