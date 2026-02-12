import allure
import pytest

from data.courier_data import (
    ERROR_NOT_ENOUGH_DATA_LOGIN,
    ERROR_ACCOUNT_NOT_FOUND
)


@allure.epic("Courier")
@allure.feature("Login courier")
class TestCourierLogin:

    @allure.title("Курьер может авторизоваться: возвращается 200 и id")
    def test_courier_can_login(self, courier_client, new_courier):
        resp = courier_client.login_courier({"login": new_courier["login"], "password": new_courier["password"]})

        assert resp.status_code == 200
        body = resp.json()
        assert "id" in body
        assert isinstance(body["id"], int)

    @allure.title("Для логина нужны обязательные поля: иначе ошибка 400")
    @pytest.mark.parametrize(
        "payload",
        [
            {"password": "123456"},
            {"login": "some_login"},
            {},
        ],
    )
    def test_login_requires_required_fields(self, courier_client, payload):
        resp = courier_client.login_courier(payload)

        assert resp.status_code == 400
        body = resp.json()
        assert "message" in body
        assert ERROR_NOT_ENOUGH_DATA_LOGIN in body["message"]

    @allure.title("Ошибка, если неверный логин или пароль: возвращается 404")
    def test_login_wrong_login_or_password(self, courier_client, new_courier):
        resp = courier_client.login_courier({"login": new_courier["login"], "password": "wrong_password"})

        assert resp.status_code == 404
        body = resp.json()
        assert "message" in body
        assert ERROR_ACCOUNT_NOT_FOUND in body["message"]

    @allure.title("Если логиниться несуществующим пользователем: возвращается 404")
    def test_login_nonexistent_user_returns_error(self, courier_client):
        resp = courier_client.login_courier({"login": "nonexistent_login_123", "password": "nonexistent_pass_123"})

        assert resp.status_code == 404
        body = resp.json()
        assert "message" in body
        assert ERROR_ACCOUNT_NOT_FOUND in body["message"]
