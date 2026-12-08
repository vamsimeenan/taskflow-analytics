# TaskFlow Analytics

Real-time task management with live analytics. Flask REST API + WebSockets (Flask-SocketIO):
every create, move or delete is pushed instantly to all open dashboards, together with
updated analytics (completion rate, tasks by status and priority, average time to done).

## Screenshot
![Dashboard](docs/dashboard.png)

## Features
- REST API for tasks (`/api/tasks`) and analytics (`/api/analytics`)
- Live kanban dashboard at `/` that updates across browsers without refreshing
- Thread-safe store, input validation, pytest suite with coverage gate
- GitHub Actions: flake8, pytest, Docker build

## Run
```bash
pip install -r requirements.txt
python run.py          # http://localhost:5000
```
Docker: `docker build -t taskflow . && docker run -p 5000:5000 taskflow`

## Test
```bash
pip install -r requirements-dev.txt
pytest
```

## API
| Method | Path | Purpose |
|---|---|---|
| GET/POST | /api/tasks | List / create (`title`, `priority`) |
| PATCH/DELETE | /api/tasks/<id> | Update `status`/`priority` / delete |
| GET | /api/analytics | Aggregated metrics |

Socket event `tasks_changed` carries `{tasks, analytics}`.
