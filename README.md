# TaskFlow Analytics

![CI/CD](https://github.com/vamsimeenan/taskflow-analytics/actions/workflows/ci.yml/badge.svg)

Real-time task management with live analytics. A Flask REST API with WebSockets (Flask-SocketIO): every create, move or delete is pushed instantly to all open dashboards, together with updated analytics.

## Features
- REST API for tasks (`/api/tasks`) and analytics (`/api/analytics`)
- Live kanban dashboard at `/` (To do, In progress, Done) that updates across browser tabs without refreshing
- Analytics: total tasks, completion rate, tasks by status and priority, average time to done
- Thread-safe in-memory store with input validation
- 7 automated tests with 100% coverage (pytest, pytest-cov)
- CI/CD with GitHub Actions: flake8 lint, tests, Docker build

## Tech stack
Python, Flask, Flask-SocketIO, pytest, flake8, Docker, GitHub Actions

## Run locally
```bash
git clone https://github.com/vamsimeenan/taskflow-analytics.git
cd taskflow-analytics
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
PORT=5003 python run.py
```
Open http://127.0.0.1:5003 in two browser tabs and add a task in one to see the other update.

On macOS, port 5000 is used by AirPlay Receiver, so use another port such as 5003.

## Run with Docker
```bash
docker build -t taskflow-analytics .
docker run -p 5003:5000 taskflow-analytics
```

## Run the tests
```bash
pip install -r requirements-dev.txt
python -m pytest
```

## API
| Method | Path | Purpose |
|---|---|---|
| GET | /health | Health check |
| GET | /api/tasks | List tasks |
| POST | /api/tasks | Create a task (`title`, `priority`) |
| PATCH | /api/tasks/<id> | Update `status` or `priority` |
| DELETE | /api/tasks/<id> | Delete a task |
| GET | /api/analytics | Aggregated metrics |

Socket event `tasks_changed` carries `{tasks, analytics}` to every connected client.

## Author
**vamsimeenan**
NIT Andhra Pradesh
Email: vamsimeenanravuri@gmail.com
GitHub: https://github.com/vamsimeenan
