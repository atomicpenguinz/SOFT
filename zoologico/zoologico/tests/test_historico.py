"""Observer: HistoricoObserver e RegistroAlteracao (RNF03)."""
import dataclasses
import datetime as dt

import pytest

from zoo.observador import HistoricoObserver
from zoo.registro_alteracao import RegistroAlteracao
from zoo.repositorio import RepositorioMemoria


def _registro(usuario):
    return RegistroAlteracao(dt.datetime(2026, 12, 2, 14, 35), usuario,
                             "Animal", 12, "estado_saude", "saudavel", "em tratamento")


def test_update_guarda_o_registro(tratador):
    historico = HistoricoObserver(RepositorioMemoria())
    registro = _registro(tratador)
    historico.update(registro)
    assert registro in historico.consultar_historico()


def test_consultar_historico_vazio():
    assert HistoricoObserver(RepositorioMemoria()).consultar_historico() == []


def test_registro_e_somente_leitura(tratador):
    registro = _registro(tratador)
    with pytest.raises(dataclasses.FrozenInstanceError):
        registro.campo = "outro"
