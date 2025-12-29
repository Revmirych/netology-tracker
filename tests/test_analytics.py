import pytest
from app.models import Task, Category

def test_analytics_endpoints(client):
    # Регистрация пользователя
    client.post("/users/register", json={
        "first_name": "Analytics",
        "last_name": "Tester",
        "username": "analyticsuser",
        "password": "analyticspass"
    })
    login = client.post("/users/login", data={"username": "analyticsuser", "password": "analyticspass"})
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Создание категорий
    cat1 = client.post("/categories/", json={"name": "Work"}, headers=headers).json()
    cat2 = client.post("/categories/", json={"name": "Personal"}, headers=headers).json()

    # Создание задач с разными статусами и приоритетами
    client.post("/tasks/", json={
        "title": "Task 1",
        "description": "Desc 1",
        "category_id": cat1["id"],
        "priority": 1,
        "due_date": "2024-12-31T10:00:00"
    }, headers=headers)

    client.post("/tasks/", json={
        "title": "Task 2",
        "description": "Desc 2",
        "category_id": cat2["id"],
        "priority": 2,
        "due_date": "2024-12-31T10:00:00"
    }, headers=headers)

    client.post("/tasks/", json={
        "title": "Task 3",
        "description": "Desc 3",
        "category_id": cat1["id"],
        "priority": 3,
        "due_date": "2024-12-31T10:00:00"
    }, headers=headers)

    # Тестирование статистики по статусам
    response = client.get("/analytics/status-statistics", headers=headers)
    assert response.status_code == 200
    status_stats = response.json()
    assert "status_counts" in status_stats
    assert "completion_rate" in status_stats
    assert "total_tasks" in status_stats

    # Тестирование статистики по приоритетам
    response = client.get("/analytics/priority-statistics", headers=headers)
    assert response.status_code == 200
    priority_stats = response.json()
    assert "priority_counts" in priority_stats
    assert "total_tasks" in priority_stats

    # Тестирование статистики по категориям
    response = client.get("/analytics/category-statistics", headers=headers)
    assert response.status_code == 200
    category_stats = response.json()
    assert "category_counts" in category_stats
    assert "total_tasks" in category_stats

    # Тестирование диаграмм
    response = client.get("/analytics/status-chart", headers=headers)
    assert response.status_code == 200
    assert "chart" in response.json()

    response = client.get("/analytics/priority-chart", headers=headers)
    assert response.status_code == 200
    assert "chart" in response.json()

    response = client.get("/analytics/completion-trend-chart", headers=headers)
    assert response.status_code == 200
    assert "chart" in response.json()

    # Тестирование полного отчета
    response = client.get("/analytics/full-report", headers=headers)
    assert response.status_code == 200
    full_report = response.json()
    assert "status_statistics" in full_report
    assert "priority_statistics" in full_report
    assert "category_statistics" in full_report
    assert "charts" in full_report