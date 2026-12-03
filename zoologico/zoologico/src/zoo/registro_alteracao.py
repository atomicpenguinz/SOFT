"""RegistroAlteracao: uma linha do histórico (RNF03)."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any

from .usuario import Usuario


@dataclass(frozen=True) 
class RegistroAlteracao:
    data_hora: datetime
    usuario: Usuario
    entidade: str 
    id_entidade: int
    campo: str
    valor_anterior: Any
    valor_posterior: Any
