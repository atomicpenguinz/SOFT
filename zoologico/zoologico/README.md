# Sistema de Gerenciamento de Zoológico

Esqueleto do código-fonte e testes unitários do projeto final de SOFT.

## Estrutura

```
src/zoo/        classes do projeto (esqueleto: lógica com NotImplementedError)
tests/          testes unitários (pytest)
pytest.ini      configura o pythonpath para src/
```

## Como rodar os testes

```
pip install -r requirements.txt
pytest
```

Enquanto a lógica não for implementada, os testes falham com
`NotImplementedError`. É o ciclo esperado: escrever o teste, ver falhar,
implementar, ver passar.

## Correspondência com o diagrama de classes

| Diagrama | Código |
|---|---|
| `TipoRecinto` | `tipo_recinto.py` |
| `Especie`, `Animal`, `Recinto` | `especie.py`, `animal.py`, `recinto.py` |
| `Usuario`, `Administrador` | `usuario.py` |
| `RegistroAlteracao` | `registro_alteracao.py` |
| `RegraAlocacao`, `RegraCapacidade`, `RegraCompatibilidade` (Strategy) | `regras.py` |
| `Observador`, `HistoricoObserver` (Observer) | `observador.py` |
| `Repositorio`, `RepositorioMemoria`, `RepositorioSQLite` | `repositorio.py` |
| `ZooService` | `zoo_service.py` |
| `AuthService` | `auth_service.py` |

Nomes de métodos seguem o Python (snake_case): `aceitaTipo` vira `aceita_tipo`.
`gerenciarAnimais()`, `gerenciarEspecies()` e `gerenciarRecintos()` do
diagrama viram quatro métodos cada (cadastrar, consultar, atualizar, remover).

## Pendências de implementação

1. Lógica de `Recinto`, `Especie.aceita_tipo` e `Usuario`.
2. `RegraCapacidade` e `RegraCompatibilidade`.
3. `RepositorioMemoria`, depois `RepositorioSQLite`.
4. `ZooService`, `AuthService` e `HistoricoObserver`.
