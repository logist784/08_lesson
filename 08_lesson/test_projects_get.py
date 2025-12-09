import pytest
from api_client import YougileAPIClient


@pytest.fixture
def api_client():
    """Фикстура для создания клиента API"""
    return YougileAPIClient()


@pytest.fixture
def test_project(api_client):
    """Фикстура для создания тестового проекта"""
    project_name = f"Test Project GET {pytest.current_time}"
    description = "Test description for GET"
    response = api_client.create_project(project_name, description)
    project_id = response.json()["id"]
    yield project_id
    # Очистка после теста
    try:
        api_client.delete_project(project_id)
    except Exception:
        pass


class TestProjectsGET:
    """Тесты для GET /api-v2/projects/{id}"""

    def test_get_project_positive(self, api_client, test_project):
        """Позитивный тест: получение существующего проекта"""
        response = api_client.get_project(test_project)

        assert response.status_code == 200, (
            f"Ожидался статус 200, получен {response.status_code}")
        project_data = response.json()
        assert "id" in project_data
        assert "name" in project_data
        assert project_data["id"] == test_project

    def test_get_project_positive_check_fields(
            self, api_client, test_project):
        """Позитивный тест: проверка наличия всех полей"""
        response = api_client.get_project(test_project)

        assert response.status_code == 200
        project_data = response.json()
        # Проверяем наличие основных полей
        assert "id" in project_data
        assert "name" in project_data
        # Описание может быть опциональным
        assert isinstance(project_data, dict)

    def test_get_project_negative_invalid_id(self, api_client):
        """Негативный тест: получение несуществующего проекта"""
        invalid_id = "999999999"
        response = api_client.get_project(invalid_id)

        assert response.status_code == 404, (
            f"Ожидался статус 404, получен {response.status_code}")

    def test_get_project_negative_invalid_format_id(self, api_client):
        """Негативный тест: получение проекта с невалидным форматом ID"""
        invalid_id = "invalid_id_format"
        response = api_client.get_project(invalid_id)

        assert response.status_code in [400, 404], (
            f"Ожидался статус 400 или 404, получен {response.status_code}")

    def test_get_project_negative_invalid_token(self, test_project):
        """Негативный тест: получение проекта с невалидным токеном"""
        client = YougileAPIClient()
        client.headers["Authorization"] = "Bearer invalid_token"
        response = client.get_project(test_project)

        assert response.status_code in [401, 403], (
            f"Ожидался статус 401 или 403, получен {response.status_code}")


@pytest.fixture(scope="session", autouse=True)
def set_current_time():
    """Фикстура для генерации уникального времени"""
    import time
    pytest.current_time = int(time.time())
