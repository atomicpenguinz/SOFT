"""Exceções de domínio do sistema."""


class AlocacaoInvalidaError(ValueError):
    """Violação de regra ao associar um animal a um recinto (RF06)."""


class RemocaoNaoPermitidaError(ValueError):
    """Remoção bloqueada por existirem animais associados."""


class PermissaoNegadaError(PermissionError):
    """Usuário sem permissão para a operação (RNF01)."""


class AutenticacaoError(Exception):
    """Login ou senha inválidos (RNF01)."""


class EntidadeNaoEncontradaError(LookupError):
    """Entidade inexistente no repositório."""
