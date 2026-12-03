import os
import requests
from dotenv import load_dotenv

load_dotenv()

class CourierAPIClient:
    def __init__(self, base_url, auth_token):
        # Гарантируем, что base_url не заканчивается на слэш, чтобы избежать //
        self.base_url = base_url.rstrip('/')
        self.auth_token = auth_token

    def _get_headers(self):
        """Формирует заголовки для запросов."""
        return {
            "Authorization": f"Bearer {self.auth_token}",
            "Content-Type": "application/json"
        }

    def get_courier_by_id(self, courier_id):
        """Получает данные курьера по ID."""
        # Путь строго соответствует fake_api.py: /api/couriers/<id>
        url = f"{self.base_url}/api/couriers/{courier_id}"
        response = requests.get(url, headers=self._get_headers())
        response.raise_for_status()
        return response.json()

    def create_courier(self, courier_data):
        """Создает нового курьера."""
        # Путь строго соответствует fake_api.py: /api/couriers
        url = f"{self.base_url}/api/couriers"
        response = requests.post(url, json=courier_data, headers=self._get_headers())
        
        # Если сервер вернет 400 (Bad Request), мы увидим детали ошибки в консоли
        if response.status_code == 400:
            print(f"\n[DEBUG] Сервер вернул 400. Ответ: {response.text}\n")
            
        response.raise_for_status()
        return response.json()

    def delete_courier(self, courier_id):
        """Удаляет курьера по ID."""
        # Путь строго соответствует fake_api.py: /api/couriers/<id>
        url = f"{self.base_url}/api/couriers/{courier_id}"
        response = requests.delete(url, headers=self._get_headers())
        
        # ВАЖНО: Не пытаемся сделать response.json() здесь.
        # При успешном удалении (204 No Content) тела ответа нет, и json() вызовет ошибку.
        # Возвращаем объект response, чтобы тест сам проверил status_code.
        return response
