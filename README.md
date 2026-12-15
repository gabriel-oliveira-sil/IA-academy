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

## Relato de Code Review com IA

### O que a ferramenta apontou
* **Padronização e Linting:** Apontou imports fora de ordem em `test_app.py` (regra `I001` do Ruff) e melhorias de legibilidade na estrutura das rotas Flask.
* **Cobertura de Testes:** Sugeriu validar cenários de erro e borda nos testes unitários com `pytest` (como payloads inválidos ou IDs inexistentes), além de estruturar o pipeline no GitHub Actions.
* **Arquitetura e Complexidade:** Sugeriu refatorações mais pesadas, como dividir a aplicação em múltiplos blueprints e adicionar camadas extras de abstração.

### O que foi aceito e aplicado
* Correção da ordenação de imports e formatação seguindo o `ruff check .`.
* Ampliação dos testes automatizados no `test_app.py` e configuração da esteira de CI no GitHub Actions para validar cada push.

### O que foi descartado
* A divisão em múltiplos blueprints e camadas extras de abstração foi descartada para manter a simplicidade e a clareza de escopo da API de tarefas, evitando over-engineering.
