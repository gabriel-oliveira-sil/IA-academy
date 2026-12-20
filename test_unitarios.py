import pytest

import app as app_module


def test_buscar_tarefa_existente_retorna_dicionario():
    # Arrange
    lista = [{"id": 1, "titulo": "Estudar python", "feito": False}]

    # Act
    resultado = app_module.buscar_tarefa(lista, 1)

    # Assert
    assert resultado == {"id": 1, "titulo": "Estudar python", "feito": False}


def test_buscar_tarefa_inexistente_retorna_none():
    # Arrange
    lista = [{"id": 1, "titulo": "Estudar python", "feito": False}]

    # Act
    resultado = app_module.buscar_tarefa(lista, 99)

    # Assert
    assert resultado is None


def test_buscar_tarefa_com_lista_vazia_retorna_none():
    # Arrange
    lista = []

    # Act
    resultado = app_module.buscar_tarefa(lista, 1)

    # Assert
    assert resultado is None


# --- Testes de filtrar_por_titulo ---

TAREFAS_DE_TESTE = [
    {"id": 1, "titulo": "Estudar python", "feito": False},
    {"id": 2, "titulo": "Estudar SQL", "feito": False},
    {"id": 3, "titulo": "Fazer exercícios", "feito": True},
]


@pytest.mark.parametrize(
    ("termo", "ids_esperados"),
    [
        ("sql", [2]),
        ("SQL", [2]),
        ("estudar", [1, 2]),
        ("xyz", []),
        ("", [1, 2, 3]),
    ],
)
def test_filtrar_por_titulo(termo, ids_esperados):
    # Arrange: TAREFAS_DE_TESTE tem 3 tarefas conhecidas

    # Act
    resultado = app_module.filtrar_por_titulo(TAREFAS_DE_TESTE, termo)

    # Assert
    assert [t["id"] for t in resultado] == ids_esperados


def test_filtrar_por_titulo_com_lista_vazia_retorna_lista_vazia():
    # Arrange
    lista = []

    # Act
    resultado = app_module.filtrar_por_titulo(lista, "sql")

    # Assert
    assert resultado == []
