import os
from dotenv import load_dotenv

load_dotenv()

# Базовый URL API Yougile
BASE_URL = "https://yougile.com/api-v2"

# Токен для авторизации (берется из переменной окружения)
API_TOKEN = os.getenv("YOUGILE_API_TOKEN", "")

# Заголовки для запросов
HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}
