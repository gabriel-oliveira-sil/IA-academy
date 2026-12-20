from flask import Flask, jsonify, request

app = Flask(__name__)

tarefas = [
    {"id": 1, "titulo": "Estudar python", "feito": False},
    {"id": 2, "titulo": "Estudar flask", "feito": True},
    {"id": 3, "titulo": "Estudar SQL", "feito": False},
    {"id": 4, "titulo": "Fazer exercícios", "feito": True},
]


def buscar_tarefa(tarefas, id_tarefa):
    for t in tarefas:
        if t["id"] == id_tarefa:
            return t
    return None


def filtrar_por_titulo(tarefas, termo):
    termo = termo.casefold()
    return [t for t in tarefas if termo in t["titulo"].casefold()]


@app.route("/tarefas/<int:id_tarefa>", methods=["PUT"])
def atualizar_tarefa(id_tarefa):
    tarefa = buscar_tarefa(tarefas, id_tarefa)
    if not tarefa:
        return jsonify({"erro": "Tarefa não encontrada"}), 404
    dados = request.get_json()
    tarefa["titulo"] = dados.get("titulo", tarefa["titulo"])
    tarefa["feito"] = dados.get("feito", tarefa["feito"])
    return jsonify(tarefa)


@app.route("/tarefas/<int:id_tarefa>", methods=["DELETE"])
def remover_tarefa(id_tarefa):
    tarefa = buscar_tarefa(tarefas, id_tarefa)
    if not tarefa:
        return jsonify({"erro": "Tarefa não encontrada"}), 404
    tarefas.remove(tarefa)
    return "", 204


@app.route("/")
def inicio():
    return "API de tarefas funcionando!"


@app.route("/tarefas")
def listar_tarefas():
    busca = request.args.get("busca")
    if busca is None:
        return jsonify(tarefas)
    return jsonify(filtrar_por_titulo(tarefas, busca))


@app.route("/tarefas/<int:id_tarefa>")
def obter_tarefa(id_tarefa):
    tarefa = buscar_tarefa(tarefas, id_tarefa)
    if not tarefa:
        return jsonify({"erro": "Tarefa não encontrada"}), 404
    return jsonify(tarefa)


@app.route("/tarefas", methods=["POST"])
def criar_tarefa():
    dados = request.get_json()
    if not dados or "titulo" not in dados:
        return jsonify({"erro": "titulo é obrigatório"}), 400
    novo_id = tarefas[-1]["id"] + 1 if tarefas else 1
    nova = {"id": novo_id, "titulo": dados["titulo"], "feito": False}
    tarefas.append(nova)
    return jsonify(nova), 201


if __name__ == "__main__":
    app.run(debug=True)
