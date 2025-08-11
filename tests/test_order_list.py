import allure
import api


@allure.suite('Список заказов')
class TestGetOrders:
    @allure.title('Получения списка всех заказов')
    @allure.description('Отправка запроса на получения списка всех заказов')
    def test_get_global_orders(self):
        response = api.get_orders()

        assert response.status_code == 200
        assert "orders" in response.json()
