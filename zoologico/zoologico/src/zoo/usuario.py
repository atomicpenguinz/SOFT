"""Usuario e Administrador (RF08, RNF01)."""
from __future__ import annotations

import hashlib


def gerar_hash(senha: str) -> str:
    """Função auxiliar (fora do diagrama) para gerar o hash da senha."""
    return hashlib.sha256(senha.encode("utf-8")).hexdigest()


class Usuario:
    def __init__(self, 
        id_usuario: int, 
        nome: str, 
        login: str, 
        senha_hash: str
    ) -> None:
        self.id_usuario = id_usuario
        self.nome = nome
        self.login = login
        self.senha_hash = senha_hash

    @property
    def id(self) -> int:
        return self.id_usuario

    def verificar_senha(self, senha: str) -> bool:
        """Compara o hash da senha informada com o hash armazenado."""
        raise NotImplementedError

    def pode_gerenciar_usuarios(self) -> bool:
        """Usuário comum não gerencia outros usuários (RF08)."""
        raise NotImplementedError


class Administrador(Usuario):
    def pode_gerenciar_usuarios(self) -> bool:
        """Administrador gerencia usuários (RF08)."""
        raise NotImplementedError
