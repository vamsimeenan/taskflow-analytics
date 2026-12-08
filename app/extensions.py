from flask_socketio import SocketIO

from .store import TaskStore

socketio = SocketIO(async_mode="threading", cors_allowed_origins="*")
store = TaskStore()
