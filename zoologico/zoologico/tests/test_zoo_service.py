"""ZooService: associação (Strategy), notificação (Observer) e remoção."""
import pytest

from conftest import novo_animal
from zoo.excecoes import AlocacaoInvalidaError, RemocaoNaoPermitidaError


class TestAssociar:
    def test_associacao_valida_aloca_o_animal(self, zoo, animal_leao, recinto_terrestre, tratador):
        zoo.associar(animal_leao, recinto_terrestre, tratador)
        assert animal_leao in zoo.consultar_ocupacao(recinto_terrestre)
        assert animal_leao.recinto is recinto_terrestre

    def test_recinto_lotado_nao_altera_nem_notifica(
        self, zoo, leao, animal_leao, recinto_terrestre, tratador, observador
    ):
        recinto_terrestre.animais.extend([novo_animal(10, leao), novo_animal(11, leao)])
        with pytest.raises(AlocacaoInvalidaError):
            zoo.associar(animal_leao, recinto_terrestre, tratador)
        assert animal_leao not in recinto_terrestre.animais
        assert observador.recebidos == []

    def test_tipo_incompativel_e_rejeitado(self, zoo, animal_leao, recinto_aquatico, tratador):
        with pytest.raises(AlocacaoInvalidaError):
            zoo.associar(animal_leao, recinto_aquatico, tratador)

    def test_associacao_notifica_observer_com_o_usuario(
        self, zoo, animal_leao, recinto_terrestre, tratador, observador
    ):
        zoo.associar(animal_leao, recinto_terrestre, tratador)
        assert len(observador.recebidos) >= 1
        assert observador.recebidos[0].usuario is tratador


class TestRemocao:
    def test_nao_remove_recinto_com_animais(self, zoo, animal_leao, recinto_terrestre, tratador):
        zoo.cadastrar_recinto(recinto_terrestre, tratador)
        zoo.associar(animal_leao, recinto_terrestre, tratador)
        with pytest.raises(RemocaoNaoPermitidaError):
            zoo.remover_recinto(recinto_terrestre.id, tratador)

    def test_nao_remove_especie_com_animais(self, zoo, leao, animal_leao, tratador):
        zoo.cadastrar_especie(leao, tratador)
        zoo.cadastrar_animal(animal_leao, tratador)
        with pytest.raises(RemocaoNaoPermitidaError):
            zoo.remover_especie(leao.id, tratador)


class TestPesquisa:
    def test_pesquisa_animal_por_nome(self, zoo, animal_leao, tratador):
        zoo.cadastrar_animal(animal_leao, tratador)
        assert animal_leao in zoo.pesquisar("Simba")

    def test_pesquisa_por_identificador(self, zoo, animal_leao, tratador):
        zoo.cadastrar_animal(animal_leao, tratador)
        assert animal_leao in zoo.pesquisar(str(animal_leao.id))


def test_atualizar_animal_gera_registro_com_valores_anterior_e_posterior(
    zoo, animal_leao, tratador, observador
):
    zoo.cadastrar_animal(animal_leao, tratador)
    observador.recebidos.clear()
    zoo.atualizar_animal(animal_leao.id, {"estado_saude": "em tratamento"}, tratador)
    registro = observador.recebidos[-1]
    assert registro.campo == "estado_saude"
    assert registro.valor_anterior == "saudavel"
    assert registro.valor_posterior == "em tratamento"
