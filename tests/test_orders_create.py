import allure
import pytest

from data.order_payloads import order_payload_with_colors


@allure.epic("Orders")
@allure.feature("Create order")
class TestOrdersCreate:

    @allure.title("Создание заказа: варианты цвета (BLACK/GREY/оба/без цвета) возвращают track")
    @pytest.mark.parametrize(
        "colors",
        [
            ["BLACK"],
            ["GREY"],
            ["BLACK", "GREY"],
            None,         
        ],
    )
    def test_create_order_with_colors_parametrized(self, orders_client, colors):
        payload = order_payload_with_colors(colors)
        resp = orders_client.create_order(payload)

        assert resp.status_code == 201
        body = resp.json()
        assert "track" in body
        assert body["track"] is not None
