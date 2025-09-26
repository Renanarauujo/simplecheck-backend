from flask import Blueprint, request, jsonify
from repositories import todo_repository
from utils.time_utils import TimeUtils

api_bp = Blueprint("api", __name__)

# ----------------------------
# POST /api/todos → criar tarefa
# ----------------------------
@api_bp.route("/todos", methods=["POST"])
def create_task():
    """
    Criar uma nova tarefa
    ---
    tags:
      - Todos
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            content:
              type: string
              example: "Estudar Flask"
            due_date:
              type: string
              example: "2025-09-25"
    responses:
      201:
        description: Tarefa criada com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            message:
              type: string
              example: "Tarefa criada com sucesso!"
      400:
        description: Parâmetros inválidos
      500:
        description: Erro interno do servidor
    """
    data = request.get_json()
    if not data or "content" not in data or "due_date" not in data:
        return jsonify({"error": "Parâmetros inválidos"}), 400

    try:
        due_date = TimeUtils.to_date(data["due_date"])
        todo_id = todo_repository.create_task(data["content"], due_date)
        return jsonify({"id": todo_id, "message": "Tarefa criada com sucesso!"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ----------------------------
# GET /api/todos → listar tarefas
# ----------------------------
@api_bp.route("/todos", methods=["GET"])
def list_todos():
    """
    Listar todas as tarefas
    ---
    tags:
      - Todos
    responses:
      200:
        description: Lista de tarefas
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              content:
                type: string
                example: "Estudar Flask"
              finish:
                type: integer
                example: 0
              created_in:
                type: string
                example: "2025-09-24"
              due_date:
                type: string
                example: "2025-09-25"
      500:
        description: Erro interno do servidor
    """
    try:
        todos = todo_repository.list_tasks()
        result = [todo.__dict__ for todo in todos]
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ----------------------------
# PUT /api/todos/<id> → atualizar tarefa
# ----------------------------
@api_bp.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    """
    Atualizar uma tarefa
    ---
    tags:
      - Todos
    parameters:
      - in: path
        name: todo_id
        type: integer
        required: true
        description: ID da tarefa
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            content:
              type: string
              example: "Estudar Flask atualizado"
            due_date:
              type: string
              example: "2025-09-26"
            finish:
              type: integer
              example: 1
    responses:
      200:
        description: Tarefa atualizada com sucesso
      400:
        description: Parâmetros inválidos
      404:
        description: Tarefa não encontrada
      500:
        description: Erro interno do servidor
    """
    data = request.get_json()
    if not data or "content" not in data or "due_date" not in data or "finish" not in data:
        return jsonify({"error": "Parâmetros inválidos"}), 400

    try:
        due_date = TimeUtils.to_date(data["due_date"])
        updated = todo_repository.update_task(todo_id, data["content"], due_date, data["finish"])

        if updated:
            return jsonify({"message": "Tarefa atualizada com sucesso!"}), 200
        else:
            return jsonify({"error": "Tarefa não encontrada"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ----------------------------
# DELETE /api/todos/<id> → excluir tarefa
# ----------------------------
@api_bp.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    """
    Excluir uma tarefa
    ---
    tags:
      - Todos
    parameters:
      - in: path
        name: todo_id
        type: integer
        required: true
        description: ID da tarefa
    responses:
      200:
        description: Tarefa excluída com sucesso
      404:
        description: Tarefa não encontrada
      500:
        description: Erro interno do servidor
    """
    try:
        deleted = todo_repository.delete_task(todo_id)
        if deleted:
            return jsonify({"message": "Tarefa excluída com sucesso!"}), 200
        else:
            return jsonify({"error": "Tarefa não encontrada"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500
