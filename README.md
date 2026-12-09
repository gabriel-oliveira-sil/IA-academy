# IA-academy
API de lista de tarefas feita em Python com Flask para praticar Git, GitHub e testes automatizados.

## O que a API faz

- `GET /` — testa se a API está rodando
- `GET /tarefas` — lista todas as tarefas (aceita `?busca=palavra` para filtrar pelo título)
- `GET /tarefas/<id>` — busca uma tarefa pelo id
- `POST /tarefas` — cria uma tarefa nova enviando `{"titulo": "nome da tarefa"}`
- `PUT /tarefas/<id>` — altera o título ou marca como feita (`{"feito": true}`)
- `DELETE /tarefas/<id>` — apaga uma tarefa pelo id

## Como rodar

Crie e ative o ambiente virtual, instale as dependências e suba o servidor:

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

## Testes

Os testes ficam separados em `test_unitarios.py` (testa a função `buscar_tarefa` direto) e `test_app.py` (testa as rotas da API). Para rodar:

```bash
pytest -v
```

## Contribuição no projeto do colega

Pull Request com revisão dos testes e isolamento de estado no repositório `api-catalogo-datasets`:
[link PR do colega](https://github.com/thiagofiel-stefanini/api-catalogo-datasets/pull/14)