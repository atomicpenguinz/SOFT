"""Classe Animal (RF01)."""
from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING, Optional

from .especie import Especie

if TYPE_CHECKING: 
    from .recinto import Recinto


class Animal:
    def __init__(
        self,
        id_animal: int,
        nome: str,
        sexo: str,
        data_nascimento: date,
        estado_saude: str,
        especie: Especie,
        recinto: Optional["Recinto"] = None,
    ) -> None:
        self.id_animal = id_animal
        self.nome = nome
        self.sexo = sexo
        self.data_nascimento = data_nascimento
        self.estado_saude = estado_saude
        self.especie = especie
        self.recinto = recinto  

    @property
    def id(self) -> int:
        return self.id_animal
