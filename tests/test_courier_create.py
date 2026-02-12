import allure
import pytest

from data.courier_data import (
    generate_courier_payload,
    ERROR_NOT_ENOUGH_DATA_CREATE,
    ERROR_LOGIN_ALREADY_USED
)


@allure.epic("Courier")
@allure.feature("Create courier")
class TestCourierCreate:

    @allure.title("Курьера можно создать: возвращается 201 и ok=true")
    def test_create_courier_success(self, courier_client):
        payload = generate_courier_payload()
        resp = courier_client.create_courier(payload)

        assert resp.status_code == 201
        assert resp.json() == {"ok": True}

        login_resp = courier_client.login_courier({"login": payload["login"], "password": payload["password"]})
        courier_id = login_resp.json().get("id")
        courier_client.delete_courier(courier_id)

    @allure.title("Нельзя создать двух одинаковых курьеров: возвращается ошибка")
    def test_cannot_create_duplicate_courier(self, courier_client):
        payload = generate_courier_payload()

        first = courier_client.create_courier(payload)
        assert first.status_code == 201
        assert first.json() == {"ok": True}

        second = courier_client.create_courier(payload)
        assert second.status_code == 409
        body = second.json()
        assert "message" in body
        assert ERROR_LOGIN_ALREADY_USED in body["message"]

        login_resp = courier_client.login_courier({"login": payload["login"], "password": payload["password"]})
        courier_id = login_resp.json().get("id")
        courier_client.delete_courier(courier_id)

    @allure.title("Чтобы создать курьера, нужны обязательные поля: иначе ошибка 400")
    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
    def test_create_courier_missing_required_field_returns_error(self, courier_client, missing_field):
        payload = generate_courier_payload()
        payload.pop(missing_field)

        resp = courier_client.create_courier(payload)
        assert resp.status_code == 400

        body = resp.json()
        assert "message" in body
        assert ERROR_NOT_ENOUGH_DATA_CREATE in body["message"]
