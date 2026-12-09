import app as app_module


def test_buscar_tarefa_existente_retorna_dicionario():
    lista = [{"id": 1, "titulo": "Estudar python", "feito": False}]

    resultado = app_module.buscar_tarefa(lista, 1)

    assert resultado == {"id": 1, "titulo": "Estudar python", "feito": False}


def test_buscar_tarefa_inexistente_retorna_none():
    lista = [{"id": 1, "titulo": "Estudar python", "feito": False}]

    resultado = app_module.buscar_tarefa(lista, 99)

    assert resultado is None


def test_buscar_tarefa_com_lista_vazia_retorna_none():
    lista = []

    resultado = app_module.buscar_tarefa(lista, 1)

    assert resultado is None