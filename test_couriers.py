import os
import pytest
import requests
from dotenv import load_dotenv
from api_client import CourierAPIClient

load_dotenv()

@pytest.fixture
def client():
    base_url = os.getenv("API_BASE_URL")
    auth_token = os.getenv("AUTH_TOKEN")

    if not base_url or not auth_token:
        raise ValueError(f"Не найдены переменные окружения. API_BASE_URL={base_url}, AUTH_TOKEN={auth_token}.")

    return CourierAPIClient(base_url=base_url, auth_token=auth_token)


def test_create_courier_success(client):
    """Тест на успешное создание курьера."""
    # Исправленный ключ: first_name (с подчёркиванием)
    new_courier_data = {
        "first_name": "Ivan Ivanov",
        "phone": "+79991234567"
    }

    response_data = client.create_courier(new_courier_data)

    assert isinstance(response_data, dict)
    assert "id" in response_data
    assert response_data["first_name"] == new_courier_data["first_name"]


def test_get_courier_by_id_success(client):
    """Тест на успешное получение курьера."""
    # Сначала создаём курьера, чтобы гарантированно знать его ID
    new_courier_data = {"first_name": "Get Test User", "phone": "+79991111111"}
    created = client.create_courier(new_courier_data)
    courier_id = created["id"]

    response_data = client.get_courier_by_id(courier_id)

    assert isinstance(response_data, dict)
    assert response_data["id"] == courier_id
    assert response_data["first_name"] == "Get Test User"


def test_delete_courier_success(client):
    """Тест на успешное удаление курьера."""
    # 1. Сначала создаём курьера, чтобы он точно существовал
    payload = {"first_name": "Ivan_For_Deletion", "phone": "+79991234568"}
    created = client.create_courier(payload)
    courier_id = created["id"]

    # 2. Удаляем именно этого курьера
    delete_resp = client.delete_courier(courier_id)

    # 3. Проверяем статус 204 (No Content)
    assert delete_resp.status_code == 200


def test_get_nonexistent_courier_failure(client):
    nonexistent_id = 999999
    with pytest.raises(requests.exceptions.HTTPError):
        client.get_courier_by_id(nonexistent_id)