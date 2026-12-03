"""RepositorioMemoria: contrato da interface Repositorio."""
import pytest

from zoo.excecoes import EntidadeNaoEncontradaError
from zoo.repositorio import RepositorioMemoria


@pytest.fixture
def repo():
    return RepositorioMemoria()


def test_salvar_e_buscar_por_id(repo, recinto_terrestre):
    repo.salvar(recinto_terrestre)
    assert repo.buscar_por_id(recinto_terrestre.id) is recinto_terrestre


def test_listar_devolve_tudo_que_foi_salvo(repo, recinto_terrestre, recinto_aquatico):
    repo.salvar(recinto_terrestre)
    repo.salvar(recinto_aquatico)
    assert set(repo.listar()) == {recinto_terrestre, recinto_aquatico}


def test_remover(repo, recinto_terrestre):
    repo.salvar(recinto_terrestre)
    repo.remover(recinto_terrestre.id)
    assert repo.listar() == []


def test_buscar_inexistente_levanta_erro(repo):
    with pytest.raises(EntidadeNaoEncontradaError):
        repo.buscar_por_id(999)
