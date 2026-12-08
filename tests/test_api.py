def test_health_and_index(client):
    assert client.get("/health").json == {"status": "ok"}
    assert b"TaskFlow" in client.get("/").data


def test_crud_flow(client):
    r = client.post("/api/tasks", json={"title": "Write docs", "priority": "high"})
    assert r.status_code == 201
    tid = r.json["id"]
    assert len(client.get("/api/tasks").json) == 1
    r = client.patch(f"/api/tasks/{tid}", json={"status": "done"})
    assert r.json["status"] == "done"
    assert client.get("/api/analytics").json["completion_rate"] == 100.0
    assert client.delete(f"/api/tasks/{tid}").status_code == 204


def test_errors(client):
    assert client.post("/api/tasks", json={}).status_code == 400
    assert client.patch("/api/tasks/x", json={"status": "done"}).status_code == 404
    t = client.post("/api/tasks", json={"title": "a"}).json
    assert client.patch(f"/api/tasks/{t['id']}", json={"status": "bad"}).status_code == 400
    assert client.delete("/api/tasks/x").status_code == 404


def test_realtime_broadcast(client, sio_client):
    sio_client.get_received()
    client.post("/api/tasks", json={"title": "Live task"})
    events = sio_client.get_received()
    assert events[-1]["name"] == "tasks_changed"
    payload = events[-1]["args"][0]
    assert payload["analytics"]["total"] == 1
    assert payload["tasks"][0]["title"] == "Live task"
