import pytest
from api_client import YougileAPIClient


@pytest.fixture
def api_client():
    """Фикстура для создания клиента API"""
    return YougileAPIClient()


@pytest.fixture
def test_project(api_client):
    """Фикстура для создания тестового проекта"""
    project_name = f"Test Project PUT {pytest.current_time}"
    response = api_client.create_project(project_name)
    project_id = response.json()["id"]
    yield project_id
    # Очистка после теста
    try:
        api_client.delete_project(project_id)
    except Exception:
        pass


class TestProjectsPUT:
    """Тесты для PUT /api-v2/projects/{id}"""

    def test_update_project_positive_name(
            self, api_client, test_project):
        """Позитивный тест: обновление имени проекта"""
        new_name = f"Updated Project {pytest.current_time}"
        response = api_client.update_project(test_project, name=new_name)

        assert response.status_code == 200, (
            f"Ожидался статус 200, получен {response.status_code}")
        project_data = response.json()
        assert project_data["name"] == new_name

    def test_update_project_positive_description(
            self, api_client, test_project):
        """Позитивный тест: обновление описания проекта"""
        new_description = "Updated description"
        response = api_client.update_project(
            test_project, description=new_description)

        assert response.status_code == 200, (
            f"Ожидался статус 200, получен {response.status_code}")
        project_data = response.json()
        assert project_data.get("description") == new_description

    def test_update_project_positive_name_and_description(
            self, api_client, test_project):
        """Позитивный тест: обновление имени и описания"""
        new_name = f"Updated Full {pytest.current_time}"
        new_description = "Full update description"
        response = api_client.update_project(
            test_project, name=new_name, description=new_description)

        assert response.status_code == 200, (
            f"Ожидался статус 200, получен {response.status_code}")
        project_data = response.json()
        assert project_data["name"] == new_name
        assert project_data.get("description") == new_description

    def test_update_project_negative_invalid_id(self, api_client):
        """Негативный тест: обновление несуществующего проекта"""
        invalid_id = "999999999"
        response = api_client.update_project(invalid_id, name="Test")

        assert response.status_code in [404, 400], (
            f"Ожидался статус 404 или 400, получен {response.status_code}")

    def test_update_project_negative_empty_name(
            self, api_client, test_project):
        """Негативный тест: обновление с пустым именем"""
        response = api_client.update_project(test_project, name="")

        assert response.status_code in [400, 422], (
            f"Ожидался статус 400 или 422, получен {response.status_code}")

    def test_update_project_negative_invalid_token(self, test_project):
        """Негативный тест: обновление с невалидным токеном"""
        client = YougileAPIClient()
        client.headers["Authorization"] = "Bearer invalid_token"
        response = client.update_project(test_project, name="Test")

        assert response.status_code in [401, 403], (
            f"Ожидался статус 401 или 403, получен {response.status_code}")


@pytest.fixture(scope="session", autouse=True)
def set_current_time():
    """Фикстура для генерации уникального времени"""
    import time
    pytest.current_time = int(time.time())
