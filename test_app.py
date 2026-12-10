import copy

import pytest

import app as app_module


@pytest.fixture(autouse=True)
def resetar_tarefas():
    copia_original = copy.deepcopy(app_module.tarefas)
    yield
    app_module.tarefas.clear()
    app_module.tarefas.extend(copy.deepcopy(copia_original))


@pytest.fixture
def cliente():
    return app_module.app.test_client()


def test_listar_tarefas(cliente):
    resposta = cliente.get("/tarefas")
    assert resposta.status_code == 200


def test_tarefa_inexistente(cliente):
    resposta = cliente.get("/tarefas/99")
    assert resposta.status_code == 404


def test_post_sem_titulo(cliente):
    resposta = cliente.post("/tarefas", json={})
    assert resposta.status_code == 400


def test_busca_por_titulo_ignora_maiusculas(cliente):
    minusculas = cliente.get("/tarefas?busca=sql")
    maiusculas = cliente.get("/tarefas?busca=SQL")
    assert minusculas.status_code == 200
    assert minusculas.get_json() == maiusculas.get_json()
    titulos = [t["titulo"] for t in minusculas.get_json()]
    assert "Estudar SQL" in titulos
    assert all("sql" in titulo.casefold() for titulo in titulos)


def test_busca_por_titulo_sem_resultado(cliente):
    resposta = cliente.get("/tarefas?busca=xyz")
    assert resposta.status_code == 200
    assert resposta.get_json() == []


def test_inicio_retorna_mensagem(cliente):
    resposta = cliente.get("/")

    assert resposta.status_code == 200
    assert "API de tarefas funcionando!" in resposta.get_data(as_text=True)


def test_obter_tarefa_existente_retorna_200(cliente):
    resposta = cliente.get("/tarefas/1")

    assert resposta.status_code == 200
    assert resposta.get_json()["titulo"] == "Estudar python"


def test_criar_tarefa_valida_retorna_201(cliente):
    corpo = {"titulo": "Aprender pytest"}

    resposta = cliente.post("/tarefas", json=corpo)

    dados = resposta.get_json()
    assert resposta.status_code == 201
    assert dados["id"] == 5
    assert dados["titulo"] == "Aprender pytest"
    assert dados["feito"] is False


def test_criar_tarefa_com_lista_vazia_gera_id_1(cliente):
    app_module.tarefas.clear()
    corpo = {"titulo": "Primeira tarefa"}

    resposta = cliente.post("/tarefas", json=corpo)

    assert resposta.status_code == 201
    assert resposta.get_json()["id"] == 1


def test_atualizar_tarefa_existente_retorna_200(cliente):
    corpo = {"titulo": "Estudar pytest", "feito": True}

    resposta = cliente.put("/tarefas/1", json=corpo)

    dados = resposta.get_json()
    assert resposta.status_code == 200
    assert dados["titulo"] == "Estudar pytest"
    assert dados["feito"] is True


def test_atualizar_tarefa_inexistente_retorna_404(cliente):
    corpo = {"titulo": "Qualquer"}

    resposta = cliente.put("/tarefas/99", json=corpo)

    assert resposta.status_code == 404


def test_remover_tarefa_existente_retorna_204(cliente):
    resposta = cliente.delete("/tarefas/1")

    assert resposta.status_code == 204
    assert cliente.get("/tarefas/1").status_code == 404


def test_remover_tarefa_inexistente_retorna_404(cliente):
    resposta = cliente.delete("/tarefas/99")

    assert resposta.status_code == 404