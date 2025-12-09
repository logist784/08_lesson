import pytest
from api_client import YougileAPIClient


@pytest.fixture
def api_client():
    """Фикстура для создания клиента API"""
    return YougileAPIClient()


@pytest.fixture
def cleanup_project(api_client):
    """Фикстура для очистки созданных проектов"""
    created_projects = []
    yield created_projects
    # Очистка после тестов
    for project_id in created_projects:
        try:
            api_client.delete_project(project_id)
        except Exception:
            pass


class TestProjectsPOST:
    """Тесты для POST /api-v2/projects"""

    def test_create_project_positive(self, api_client, cleanup_project):
        """Позитивный тест: создание проекта с валидными данными"""
        project_name = f"Test Project {pytest.current_time}"
        response = api_client.create_project(project_name)

        assert response.status_code == 201, (
            f"Ожидался статус 201, получен {response.status_code}")
        assert response.json() is not None
        project_data = response.json()
        assert "id" in project_data
        assert project_data["name"] == project_name

        # Сохраняем ID для очистки
        cleanup_project.append(project_data["id"])

    def test_create_project_with_description_positive(
            self, api_client, cleanup_project):
        """Позитивный тест: создание проекта с описанием"""
        project_name = f"Test Project Desc {pytest.current_time}"
        description = "Test description"
        response = api_client.create_project(project_name, description)

        assert response.status_code == 201, (
            f"Ожидался статус 201, получен {response.status_code}")
        project_data = response.json()
        assert project_data["name"] == project_name
        assert project_data.get("description") == description

        cleanup_project.append(project_data["id"])

    def test_create_project_negative_empty_name(self, api_client):
        """Негативный тест: создание проекта с пустым именем"""
        response = api_client.create_project("")

        assert response.status_code in [400, 422], (
            f"Ожидался статус 400 или 422, получен {response.status_code}")

    def test_create_project_negative_missing_name(self, api_client):
        """Негативный тест: создание проекта без имени"""
        import requests
        url = f"{api_client.base_url}/projects"
        # Отправляем запрос без обязательного поля name
        response = requests.post(url, json={}, headers=api_client.headers)

        assert response.status_code in [400, 422], (
            f"Ожидался статус 400 или 422, получен {response.status_code}")

    def test_create_project_negative_invalid_token(self):
        """Негативный тест: создание проекта с невалидным токеном"""
        client = YougileAPIClient()
        client.headers["Authorization"] = "Bearer invalid_token"
        response = client.create_project("Test Project")

        assert response.status_code in [401, 403], (
            f"Ожидался статус 401 или 403, получен {response.status_code}")


@pytest.fixture(scope="session", autouse=True)
def set_current_time():
    """Фикстура для генерации уникального времени"""
    import time
    pytest.current_time = int(time.time())
