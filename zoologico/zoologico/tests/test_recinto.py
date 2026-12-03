"""Regras de ocupação do Recinto (RF05)."""
from conftest import novo_animal


def test_vagas_disponiveis_recinto_vazio(recinto_terrestre):
    assert recinto_terrestre.vagas_disponiveis() == 2


def test_vagas_disponiveis_diminui_com_animais(leao, recinto_terrestre):
    recinto_terrestre.animais.append(novo_animal(10, leao))
    assert recinto_terrestre.vagas_disponiveis() == 1


def test_esta_lotado_so_quando_sem_vagas(leao, recinto_terrestre):
    assert not recinto_terrestre.esta_lotado()
    recinto_terrestre.animais.extend([novo_animal(10, leao), novo_animal(11, leao)])
    assert recinto_terrestre.esta_lotado()


def test_adicionar_animal(animal_leao, recinto_terrestre):
    recinto_terrestre.adicionar_animal(animal_leao)
    assert animal_leao in recinto_terrestre.animais


def test_remover_animal(animal_leao, recinto_terrestre):
    recinto_terrestre.animais.append(animal_leao)
    recinto_terrestre.remover_animal(animal_leao)
    assert animal_leao not in recinto_terrestre.animais
