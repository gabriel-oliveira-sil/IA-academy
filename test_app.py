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