import pytest
from api.courier_client import CourierClient
from api.orders_client import OrdersClient
from data.urls import BASE_URL
from data.courier_data import generate_courier_payload


@pytest.fixture
def courier_client():
    return CourierClient(BASE_URL)


@pytest.fixture
def orders_client():
    return OrdersClient(BASE_URL)


@pytest.fixture
def new_courier(courier_client):
    payload = generate_courier_payload()
    courier_client.create_courier(payload)

    yield payload

    login_payload = {"login": payload["login"], "password": payload["password"]}
    login_resp = courier_client.login_courier(login_payload)
    if login_resp.status_code == 200:
        courier_id = login_resp.json().get("id")
        if courier_id:
            courier_client.delete_courier(courier_id)
