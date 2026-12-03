"""Camada de persistência (padrão arquitetural Repository)."""
from __future__ import annotations

import sqlite3
from abc import ABC, abstractmethod
from typing import Any


class Repositorio(ABC):

    @abstractmethod
    def salvar(self, entidade: Any) -> None: ...

    @abstractmethod
    def buscar_por_id(self, id_: int) -> Any:
        """Lança EntidadeNaoEncontradaError se não existir."""

    @abstractmethod
    def listar(self) -> list[Any]: ...

    @abstractmethod
    def remover(self, id_: int) -> None: ...


class RepositorioMemoria(Repositorio):
    """Usado nos testes: sem arquivo nem banco."""

    def __init__(self) -> None:
        self._dados: dict[int, Any] = {}

    def salvar(self, entidade: Any) -> None:
        raise NotImplementedError

    def buscar_por_id(self, id_: int) -> Any:
        raise NotImplementedError

    def listar(self) -> list[Any]:
        raise NotImplementedError

    def remover(self, id_: int) -> None:
        raise NotImplementedError


class RepositorioSQLite(Repositorio):
    """Uso real: persiste entre execuções."""

    def __init__(self, caminho: str) -> None:
        self.caminho = caminho
        self.conexao = sqlite3.connect(caminho)

    def salvar(self, entidade: Any) -> None:
        raise NotImplementedError

    def buscar_por_id(self, id_: int) -> Any:
        raise NotImplementedError

    def listar(self) -> list[Any]:
        raise NotImplementedError

    def remover(self, id_: int) -> None:
        raise NotImplementedError
