from app import app

def test_listar_tarefas():
    cliente = app.test_client()
    resposta = cliente.get("/tarefas")
    assert resposta.status_code == 200

def test_tarefa_inexistente():
    cliente = app.test_client()
    resposta = cliente.get("/tarefas/99")
    assert resposta.status_code == 404

    