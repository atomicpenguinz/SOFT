"""Strategy: cada regra de alocação é testada sozinha (RF06)."""
import pytest

from conftest import novo_animal
from zoo.excecoes import AlocacaoInvalidaError
from zoo.regras import RegraCapacidade, RegraCompatibilidade


class TestRegraCapacidade:
    def test_aceita_quando_ha_vaga(self, animal_leao, recinto_terrestre):
        RegraCapacidade().validar(animal_leao, recinto_terrestre)  # não lança

    def test_rejeita_recinto_lotado(self, leao, animal_leao, recinto_terrestre):
        recinto_terrestre.animais.extend([novo_animal(10, leao), novo_animal(11, leao)])
        with pytest.raises(AlocacaoInvalidaError):
            RegraCapacidade().validar(animal_leao, recinto_terrestre)


class TestRegraCompatibilidade:
    def test_aceita_tipo_compativel(self, animal_leao, recinto_terrestre):
        RegraCompatibilidade().validar(animal_leao, recinto_terrestre)  # não lança

    def test_rejeita_tipo_incompativel(self, animal_leao, recinto_aquatico):
        with pytest.raises(AlocacaoInvalidaError):
            RegraCompatibilidade().validar(animal_leao, recinto_aquatico)
