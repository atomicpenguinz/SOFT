"""Classe Especie (RF02)."""
from __future__ import annotations

from .tipo_recinto import TipoRecinto


class Especie:
    def __init__(
        self,
        id_especie: int,
        nome_comum: str,
        nome_cientifico: str,
        tipos_compativeis: set[TipoRecinto],
    ) -> None:
        self.id_especie = id_especie
        self.nome_comum = nome_comum
        self.nome_cientifico = nome_cientifico
        self.tipos_compativeis = set(tipos_compativeis)

    @property
    def id(self) -> int:
        return self.id_especie

    def aceita_tipo(self, tipo: TipoRecinto) -> bool:
        """Retorna True se o tipo de recinto é compatível com a espécie (RF06)."""
        raise NotImplementedError
