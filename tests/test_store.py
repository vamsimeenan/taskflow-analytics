import pytest

from app.store import TaskStore


def test_create_validation():
    s = TaskStore()
    with pytest.raises(ValueError):
        s.create("  ")
    with pytest.raises(ValueError):
        s.create("x", "urgent")


def test_update_delete_errors():
    s = TaskStore()
    t = s.create("a")
    with pytest.raises(KeyError):
        s.update("nope", status="done")
    with pytest.raises(ValueError):
        s.update(t["id"], status="bad")
    with pytest.raises(ValueError):
        s.update(t["id"], priority="bad")
    with pytest.raises(KeyError):
        s.delete("nope")


def test_analytics():
    s = TaskStore()
    assert s.analytics()["completion_rate"] == 0.0
    a = s.create("a", "high")
    s.create("b")
    s.update(a["id"], status="done", priority="low")
    stats = s.analytics()
    assert stats["total"] == 2
    assert stats["completion_rate"] == 50.0
    assert stats["by_status"]["done"] == 1
    assert stats["avg_completion_seconds"] is not None
    s.update(a["id"], status="todo")
    assert s.analytics()["avg_completion_seconds"] is None
