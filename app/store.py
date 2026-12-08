import threading
import uuid
from datetime import datetime, timezone

STATUSES = ("todo", "in_progress", "done")
PRIORITIES = ("low", "medium", "high")


def _now():
    return datetime.now(timezone.utc).isoformat()


class TaskStore:
    """Thread-safe in-memory task store with analytics."""

    def __init__(self):
        self._tasks = {}
        self._lock = threading.Lock()

    def create(self, title, priority="medium"):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("title is required")
        if priority not in PRIORITIES:
            raise ValueError("priority must be one of: " + ", ".join(PRIORITIES))
        task = {"id": uuid.uuid4().hex[:8], "title": title.strip(),
                "priority": priority, "status": "todo",
                "created_at": _now(), "completed_at": None}
        with self._lock:
            self._tasks[task["id"]] = task
        return dict(task)

    def list(self):
        with self._lock:
            return [dict(t) for t in self._tasks.values()]

    def update(self, task_id, status=None, priority=None):
        with self._lock:
            task = self._tasks.get(task_id)
            if task is None:
                raise KeyError(task_id)
            if status is not None:
                if status not in STATUSES:
                    raise ValueError("status must be one of: " + ", ".join(STATUSES))
                task["status"] = status
                task["completed_at"] = _now() if status == "done" else None
            if priority is not None:
                if priority not in PRIORITIES:
                    raise ValueError("priority must be one of: " + ", ".join(PRIORITIES))
                task["priority"] = priority
            return dict(task)

    def delete(self, task_id):
        with self._lock:
            if self._tasks.pop(task_id, None) is None:
                raise KeyError(task_id)

    def clear(self):
        with self._lock:
            self._tasks.clear()

    def analytics(self):
        tasks = self.list()
        total = len(tasks)
        by_status = {s: 0 for s in STATUSES}
        by_priority = {p: 0 for p in PRIORITIES}
        durations = []
        for t in tasks:
            by_status[t["status"]] += 1
            by_priority[t["priority"]] += 1
            if t["completed_at"]:
                start = datetime.fromisoformat(t["created_at"])
                end = datetime.fromisoformat(t["completed_at"])
                durations.append((end - start).total_seconds())
        done = by_status["done"]
        return {
            "total": total,
            "by_status": by_status,
            "by_priority": by_priority,
            "completion_rate": round(100 * done / total, 1) if total else 0.0,
            "avg_completion_seconds": (
                round(sum(durations) / len(durations), 1) if durations else None),
        }
