import allure


@allure.epic("Orders")
@allure.feature("Orders list")
class TestOrdersList:

    @allure.title("Получение списка заказов: тело ответа содержит список orders")
    def test_orders_list_returns_orders(self, orders_client):
        resp = orders_client.get_orders_list()

        assert resp.status_code == 200
        body = resp.json()
        assert "orders" in body
        assert isinstance(body["orders"], list)
