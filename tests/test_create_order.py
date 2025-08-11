import pytest
import allure
import api
import helpers


@allure.suite('Создание заказа')
class TestCreateOrders:
    @allure.title('Тесты на создание заказа')
    @allure.description('Генерирация данных о заказе и отправка запроса')
    @pytest.mark.parametrize('color', (['BLACK'], ['GREY'], ['BLACK', 'GREY'], ''))
    def test_successful_order_creation(self, color: list):
        order_info = helpers.generate_order_data(color)
        response = api.create_order(order_info)

        assert response.status_code == 201
        assert "track" in response.json()
