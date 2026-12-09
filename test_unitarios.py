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