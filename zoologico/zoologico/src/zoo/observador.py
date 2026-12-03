"""Padrão Observer: histórico de alterações (RNF03)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from .registro_alteracao import RegistroAlteracao
from .repositorio import Repositorio


class Observador(ABC):
    @abstractmethod
    def update(self, registro: RegistroAlteracao) -> None:
        """Chamado pelo SistemaZoo a cada alteração."""


class HistoricoObserver(Observador):
    def __init__(self, repositorio: Repositorio) -> None:
        self.repositorio = repositorio

    def update(self, registro: RegistroAlteracao) -> None:
        """Salva o registro no repositório."""
        raise NotImplementedError

    def consultar_historico(self) -> list[RegistroAlteracao]:
        """Devolve todos os registros guardados (RF de consulta do histórico)."""
        raise NotImplementedError
