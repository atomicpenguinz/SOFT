import datetime as dt

import pytest

from zoo.animal import Animal
from zoo.auth_service import AuthService
from zoo.especie import Especie
from zoo.observador import Observador
from zoo.recinto import Recinto
from zoo.registro_alteracao import RegistroAlteracao
from zoo.repositorio import RepositorioMemoria
from zoo.tipo_recinto import TipoRecinto
from zoo.usuario import Administrador, Usuario, gerar_hash
from zoo.sistema_Zoo import SistemaZoo


def novo_animal(id_animal, especie, nome=None):
    return Animal(id_animal, nome or f"animal{id_animal}", "M",
                  dt.date(2020, 1, 1), "saudavel", especie)


class ObservadorFalso(Observador):
    """Guarda os registros recebidos, para verificar as notificações."""

    def __init__(self):
        self.recebidos: list[RegistroAlteracao] = []

    def update(self, registro):
        self.recebidos.append(registro)


@pytest.fixture
def leao():
    return Especie(1, "Leão", "Panthera leo", {TipoRecinto.TERRESTRE})


@pytest.fixture
def tambaqui():
    return Especie(2, "Tambaqui", "Colossoma macropomum", {TipoRecinto.AQUATICO})


@pytest.fixture
def animal_leao(leao):
    return novo_animal(1, leao, "Simba")


@pytest.fixture
def recinto_terrestre():
    return Recinto(1, "Savana", 2, TipoRecinto.TERRESTRE)


@pytest.fixture
def recinto_aquatico():
    return Recinto(2, "Tanque", 5, TipoRecinto.AQUATICO)


@pytest.fixture
def admin():
    return Administrador(1, "Ana", "ana", gerar_hash("admin123"))


@pytest.fixture
def tratador():
    return Usuario(2, "Bia", "bia", gerar_hash("1234"))


@pytest.fixture
def observador():
    return ObservadorFalso()


@pytest.fixture
def zoo(observador):
    servico = SistemaZoo(RepositorioMemoria(), RepositorioMemoria(), RepositorioMemoria())
    servico.add_observer(observador)
    return servico


@pytest.fixture
def auth(admin, tratador):
    repo = RepositorioMemoria()
    repo.salvar(admin)
    repo.salvar(tratador)
    return AuthService(repo)
