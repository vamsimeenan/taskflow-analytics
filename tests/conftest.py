import pytest

from app import create_app
from app.extensions import socketio, store


@pytest.fixture
def app():
    store.clear()
    return create_app()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def sio_client(app):
    return socketio.test_client(app)
