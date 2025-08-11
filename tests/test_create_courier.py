import pytest
import allure
import data
import api
import helpers


@allure.suite('Создание курьера')
class TestCreateCourier:
    @allure.title('Создание курьера')
    @allure.description('Создание нового курьера и отправка запрос на создание')
    def test_create_courier(self, courier_credentials):
        create_response = api.create_courier(courier_credentials)

        assert create_response.status_code == 201
        assert "ok" in create_response.json() and create_response.json()["ok"] is True


    @allure.title('Создание двух одинаковых курьеров')
    @allure.description('Создание нового курьера и отправка двух запросов на его создание')
    def test_create_duplicated_courier(self, courier_credentials):
        create_response = api.create_courier(courier_credentials)
        assert create_response.status_code == 201

        create_response2 = api.create_courier(courier_credentials)
        assert create_response2.status_code == 409
        assert create_response2.json()["message"] == data.CREATE_COURIER_DUPLICATION_ERROR_TEXT


    @allure.title('Создание курьера с пустым обязательным полем')
    @allure.description('Создаем курьера с пустым обязательным полем (логин или пароль) и отправка запроса на его создание')
    @pytest.mark.parametrize(
        'credentials',
        [
            helpers.generate_new_courier_personal_data(empty_field='login'),
            helpers.generate_new_courier_personal_data(empty_field='password')
        ]
    )
    def test_create_courier_with_empty_login_or_password(self, credentials):
        create_response = api.create_courier(credentials)

        assert create_response.status_code == 400
        assert create_response.json()["message"] == data.CREATE_COURIER_EMPTY_FIELD_ERROR_TEXT


    @allure.title('Создание курьера без имени')
    @allure.description('Создание курьера без имени и отправка запрос на его создание')
    def test_create_courier_with_empty_name(self, courier_credentials):
        courier_credentials['firstName'] = ''
        create_response = api.create_courier(courier_credentials)
        response_json = create_response.json()

        assert create_response.status_code == 201
        assert "ok" in response_json and response_json["ok"] is True
