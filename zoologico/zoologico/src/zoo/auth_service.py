"""Autenticação e gerenciamento de usuários (RF08, RNF01)."""
from __future__ import annotations

from .repositorio import Repositorio
from .usuario import Usuario


class AuthService:
    def __init__(self, repositorio: Repositorio) -> None:
        self.repositorio = repositorio

    def login(self, login: str, senha: str) -> Usuario:
        """Lança AutenticacaoError se login ou senha forem inválidos."""
        raise NotImplementedError

    def cadastrar_usuario(self, usuario: Usuario, solicitante: Usuario) -> None:
        """Lança PermissaoNegadaError se o solicitante não for administrador."""
        raise NotImplementedError

    def atualizar_usuario(self, usuario: Usuario, solicitante: Usuario) -> None:
        """Lança PermissaoNegadaError se o solicitante não for administrador."""
        raise NotImplementedError

    def remover_usuario(self, id_usuario: int, solicitante: Usuario) -> None:
        """Lança PermissaoNegadaError se o solicitante não for administrador."""
        raise NotImplementedError

    def consultar_usuario(self, id_usuario: int) -> Usuario:
        raise NotImplementedError
