"""Classe Recinto (RF03, RF05)."""
from __future__ import annotations

from typing import TYPE_CHECKING

from .tipo_recinto import TipoRecinto

if TYPE_CHECKING:
    from .animal import Animal


class Recinto:
    def __init__(
        self,
        id_recinto: int,
        nome: str,
        capacidade_maxima: int,
        tipo: TipoRecinto,
    ) -> None:
        self.id_recinto = id_recinto
        self.nome = nome
        self.capacidade_maxima = capacidade_maxima
        self.tipo = tipo
        self.animais: list[Animal] = []

    @property
    def id(self) -> int:
        return self.id_recinto

    def vagas_disponiveis(self) -> int:
        """Capacidade máxima menos a quantidade de animais presentes."""
        raise NotImplementedError

    def esta_lotado(self) -> bool:
        """True se não há mais vagas (base da RegraCapacidade, RF06)."""
        raise NotImplementedError

    def adicionar_animal(self, animal: Animal) -> None:
        """Inclui o animal no recinto. A validação das regras é do SistemaZoo."""
        raise NotImplementedError

    def remover_animal(self, animal: Animal) -> None:
        """Retira o animal do recinto."""
        raise NotImplementedError
