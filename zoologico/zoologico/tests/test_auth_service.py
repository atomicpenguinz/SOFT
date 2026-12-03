"""AuthService e permissões (RF08, RNF01)."""
import pytest

from zoo.excecoes import AutenticacaoError, PermissaoNegadaError
from zoo.usuario import Usuario, gerar_hash


def test_login_correto_devolve_o_usuario(auth, admin):
    assert auth.login("ana", "admin123") is admin


def test_login_com_senha_errada_falha(auth):
    with pytest.raises(AutenticacaoError):
        auth.login("ana", "errada")


def test_login_inexistente_falha(auth):
    with pytest.raises(AutenticacaoError):
        auth.login("ninguem", "x")


def test_usuario_comum_nao_cadastra_usuario(auth, tratador):
    novo = Usuario(3, "Caio", "caio", gerar_hash("abc"))
    with pytest.raises(PermissaoNegadaError):
        auth.cadastrar_usuario(novo, tratador)


def test_administrador_cadastra_e_consulta_usuario(auth, admin):
    novo = Usuario(3, "Caio", "caio", gerar_hash("abc"))
    auth.cadastrar_usuario(novo, admin)
    assert auth.consultar_usuario(3) is novo


def test_usuario_comum_nao_remove_usuario(auth, tratador):
    with pytest.raises(PermissaoNegadaError):
        auth.remover_usuario(1, tratador)
