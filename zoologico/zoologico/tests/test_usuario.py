"""Usuario e Administrador: senha e permissão."""
from zoo.usuario import Administrador, Usuario, gerar_hash


def test_verificar_senha_correta():
    u = Usuario(1, "Bia", "bia", gerar_hash("1234"))
    assert u.verificar_senha("1234")


def test_verificar_senha_errada():
    u = Usuario(1, "Bia", "bia", gerar_hash("1234"))
    assert not u.verificar_senha("0000")


def test_usuario_comum_nao_gerencia_usuarios():
    assert not Usuario(1, "Bia", "bia", gerar_hash("1")).pode_gerenciar_usuarios()


def test_administrador_gerencia_usuarios():
    assert Administrador(2, "Ana", "ana", gerar_hash("1")).pode_gerenciar_usuarios()
