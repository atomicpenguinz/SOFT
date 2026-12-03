"""Enumeração dos tipos de recinto."""
from enum import Enum


class TipoRecinto(Enum):
    AQUATICO = "aquatico"
    TERRESTRE = "terrestre"
    AVIARIO = "aviario"
