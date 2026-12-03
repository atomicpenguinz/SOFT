"""Padrão Strategy: regras de alocação de animais em recintos (RF06)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from .animal import Animal
from .recinto import Recinto


class RegraAlocacao(ABC):
    @abstractmethod
    def validar(self, animal: Animal, recinto: Recinto) -> None:
        """Lança AlocacaoInvalidaError se a regra for violada."""


class RegraCapacidade(RegraAlocacao):
    def validar(self, animal: Animal, recinto: Recinto) -> None:
        """Falha se o recinto já atingiu a capacidade máxima."""
        raise NotImplementedError


class RegraCompatibilidade(RegraAlocacao):
    def validar(self, animal: Animal, recinto: Recinto) -> None:
        """Falha se o tipo do recinto não é aceito pela espécie do animal."""
        raise NotImplementedError
