from flask import Flask

from .extensions import socketio


def create_app():
    app = Flask(__name__)
    from .routes import bp
    app.register_blueprint(bp)
    socketio.init_app(app)
    return app
