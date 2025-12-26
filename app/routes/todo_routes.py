from flask import Blueprint, jsonify, request
from app.controllers.todo_controllers import (
    create_todo,
    get_all_todos,
    update_todo,
    delete_todo
)

todo_bp = Blueprint('todos', __name__)

@todo_bp.route("/", methods=["POST"])
def add_todos():
    return jsonify(create_todo(request.json)), 201

@todo_bp.route("/", methods=["GET"])
def fetch_todos():
    return jsonify(get_all_todos()), 200

@todo_bp.route("/<todo_id>", methods=["PUT"])
def edit_todo(todo_id):
    return jsonify(update_todo(todo_id, request.json))

@todo_bp.route("/<todo_id>", methods=["DELETE"])
def remove_todo(todo_id):
    return delete_todo(todo_id)