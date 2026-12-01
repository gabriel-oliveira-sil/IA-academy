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
