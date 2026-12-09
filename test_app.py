from app import app


def test_listar_tarefas():
    cliente = app.test_client()
    resposta = cliente.get("/tarefas")
    assert resposta.status_code == 200


def test_tarefa_inexistente():
    cliente = app.test_client()
    resposta = cliente.get("/tarefas/99")
    assert resposta.status_code == 404


def test_post_sem_titulo():
    cliente = app.test_client()
    resposta = cliente.post("/tarefas", json={})
    assert resposta.status_code == 400


def test_busca_por_titulo_ignora_maiusculas():
    cliente = app.test_client()
    minusculas = cliente.get("/tarefas?busca=sql")
    maiusculas = cliente.get("/tarefas?busca=SQL")
    assert minusculas.status_code == 200
    assert minusculas.get_json() == maiusculas.get_json()
    titulos = [t["titulo"] for t in minusculas.get_json()]
    assert "Estudar SQL" in titulos
    assert all("sql" in titulo.casefold() for titulo in titulos)


def test_busca_por_titulo_sem_resultado():
    cliente = app.test_client()
    resposta = cliente.get("/tarefas?busca=xyz")
    assert resposta.status_code == 200
    assert resposta.get_json() == []
