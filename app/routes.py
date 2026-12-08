from flask import Blueprint, jsonify, request, send_from_directory

from .extensions import socketio, store

bp = Blueprint("api", __name__)


def _broadcast():
    socketio.emit("tasks_changed", {"tasks": store.list(), "analytics": store.analytics()})


def _error(message, code):
    return jsonify({"error": message}), code


@bp.get("/")
def index():
    return send_from_directory(bp.root_path + "/static", "index.html")


@bp.get("/health")
def health():
    return jsonify({"status": "ok"})


@bp.get("/api/tasks")
def list_tasks():
    return jsonify(store.list())


@bp.post("/api/tasks")
def create_task():
    data = request.get_json(silent=True) or {}
    try:
        task = store.create(data.get("title"), data.get("priority", "medium"))
    except ValueError as exc:
        return _error(str(exc), 400)
    _broadcast()
    return jsonify(task), 201


@bp.patch("/api/tasks/<task_id>")
def update_task(task_id):
    data = request.get_json(silent=True) or {}
    try:
        task = store.update(task_id, data.get("status"), data.get("priority"))
    except KeyError:
        return _error("task not found", 404)
    except ValueError as exc:
        return _error(str(exc), 400)
    _broadcast()
    return jsonify(task)


@bp.delete("/api/tasks/<task_id>")
def delete_task(task_id):
    try:
        store.delete(task_id)
    except KeyError:
        return _error("task not found", 404)
    _broadcast()
    return "", 204


@bp.get("/api/analytics")
def analytics():
    return jsonify(store.analytics())


@socketio.on("connect")
def on_connect():
    socketio.emit("tasks_changed", {"tasks": store.list(), "analytics": store.analytics()})
