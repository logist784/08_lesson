import requests
from config import BASE_URL, HEADERS


class YougileAPIClient:
    """Клиент для работы с API Yougile"""

    def __init__(self):
        self.base_url = BASE_URL
        self.headers = HEADERS

    def create_project(self, name, description=None):
        """Создать проект"""
        url = f"{self.base_url}/projects"
        data = {"name": name}
        if description:
            data["description"] = description
        response = requests.post(url, json=data, headers=self.headers)
        return response

    def get_project(self, project_id):
        """Получить проект по ID"""
        url = f"{self.base_url}/projects/{project_id}"
        response = requests.get(url, headers=self.headers)
        return response

    def update_project(self, project_id, name=None, description=None):
        """Обновить проект"""
        url = f"{self.base_url}/projects/{project_id}"
        data = {}
        if name:
            data["name"] = name
        if description is not None:
            data["description"] = description
        response = requests.put(url, json=data, headers=self.headers)
        return response

    def delete_project(self, project_id):
        """Удалить проект"""
        url = f"{self.base_url}/projects/{project_id}"
        response = requests.delete(url, headers=self.headers)
        return response
