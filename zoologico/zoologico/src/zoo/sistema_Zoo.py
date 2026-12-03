"""Serviço principal: CRUD, associação, ocupação, pesquisa e notificação.

É o *Context* do Strategy (lista ``regras``) e o *Subject* do Observer
(lista ``observers``). Os dados são persistidos via ``Repositorio``.
"""
from __future__ import annotations

from typing import Any, Optional

from .animal import Animal
from .especie import Especie
from .observador import Observador
from .recinto import Recinto
from .regras import RegraAlocacao, RegraCapacidade, RegraCompatibilidade
from .registro_alteracao import RegistroAlteracao
from .repositorio import Repositorio
from .usuario import Usuario


class ZooService:
    def __init__(
        self,
        repo_animais: Repositorio,
        repo_especies: Repositorio,
        repo_recintos: Repositorio,
        regras: Optional[list[RegraAlocacao]] = None,
        observers: Optional[list[Observador]] = None,
    ) -> None:
        self.repo_animais = repo_animais
        self.repo_especies = repo_especies
        self.repo_recintos = repo_recintos
        self.regras = (
            list(regras) if regras is not None
            else [RegraCapacidade(), RegraCompatibilidade()]
        )
        self.observers = list(observers) if observers is not None else []

    def cadastrar_animal(self, animal: Animal, usuario: Usuario) -> None:
        raise NotImplementedError

    def consultar_animal(self, id_animal: int) -> Animal:
        raise NotImplementedError

    def atualizar_animal(
        self, id_animal: int, alteracoes: dict[str, Any], usuario: Usuario
    ) -> None:
        """Gera um RegistroAlteracao por campo alterado (RNF03)."""
        raise NotImplementedError

    def remover_animal(self, id_animal: int, usuario: Usuario) -> None:
        raise NotImplementedError

    def cadastrar_especie(self, especie: Especie, usuario: Usuario) -> None:
        raise NotImplementedError

    def consultar_especie(self, id_especie: int) -> Especie:
        raise NotImplementedError

    def atualizar_especie(
        self, id_especie: int, alteracoes: dict[str, Any], usuario: Usuario
    ) -> None:
        raise NotImplementedError

    def remover_especie(self, id_especie: int, usuario: Usuario) -> None:
        """Bloqueia a remoção se houver animais da espécie (regra a definir)."""
        raise NotImplementedError

    def cadastrar_recinto(self, recinto: Recinto, usuario: Usuario) -> None:
        raise NotImplementedError

    def consultar_recinto(self, id_recinto: int) -> Recinto:
        raise NotImplementedError

    def atualizar_recinto(
        self, id_recinto: int, alteracoes: dict[str, Any], usuario: Usuario
    ) -> None:
        raise NotImplementedError

    def remover_recinto(self, id_recinto: int, usuario: Usuario) -> None:
        raise NotImplementedError

    def associar(self, animal: Animal, recinto: Recinto, usuario: Usuario) -> None:
        """Executa todas as regras (Strategy); se passarem, aloca o animal e
        notifica os observers. Se alguma falhar, nada é alterado."""
        raise NotImplementedError

    def consultar_ocupacao(self, recinto: Recinto) -> list[Animal]:
        """Lista os animais alocados no recinto (RF05)."""
        raise NotImplementedError

    def pesquisar(self, termo: str) -> list[Any]:
        """Busca animais, espécies e recintos por identificador ou nome."""
        raise NotImplementedError

    def add_observer(self, observador: Observador) -> None:
        raise NotImplementedError

    def notify_observers(self, registro: RegistroAlteracao) -> None:
        raise NotImplementedError
