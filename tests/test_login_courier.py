import data
import api
import allure
import helpers


@allure.suite('Логин курьера')
class TestLoginCourier:
    @allure.title('Успешная авторизация курьера')
    @allure.description('Создание курьера, отправка запроса на его создание и авторизацию')
    def test_successful_courier_login(self, created_courier_credentials):
        login_data = helpers.create_login_data(created_courier_credentials)
        login_response = api.login_courier(login_data)

        assert login_response.status_code == 200
        assert "id" in login_response.json()


    @allure.title('Авторизация с неверным логином')
    @allure.description('Создание курьера, отправка запроса на его создание и запроса на авторизацию с неверным логином')
    def test_courier_login_with_incorrect_login(self, created_courier_credentials):
        login_data = helpers.create_login_data(created_courier_credentials)
        new_data = helpers.generate_new_courier_personal_data()
        login_data['login'] = new_data['login']

        login_response = api.login_courier(login_data)

        assert login_response.status_code == 404
        assert login_response.json()["message"] == data.LOGIN_WITH_INCORRECT_CREDENTIALS_ERROR_TEXT


    @allure.title('Авторизация с неверным паролем')
    @allure.description('Создание курьера, отправка запроса на его создание и запроса на авторизацию с неверным паролем')
    def test_courier_login_with_incorrect_password(self, created_courier_credentials):
        login_data = helpers.create_login_data(created_courier_credentials)
        new_data = helpers.generate_new_courier_personal_data()
        login_data['password'] = new_data['password']

        login_response = api.login_courier(login_data)

        assert login_response.status_code == 404
        assert login_response.json()["message"] == data.LOGIN_WITH_INCORRECT_CREDENTIALS_ERROR_TEXT


    @allure.title('Авторизация курьера без логина')
    @allure.description('Создание курьера, отправка запрос на его создание и запроса на авторизацию без логина')
    def test_courier_login_with_empty_login(self, created_courier_credentials):
        login_data = helpers.create_login_data(created_courier_credentials)
        login_data['login'] = ''

        login_response = api.login_courier(login_data)

        assert login_response.status_code == 400
        assert login_response.json()["message"] == data.LOGIN_WITH_EMPTY_FIELD_ERROR_TEXT


    @allure.title('Авторизация курьера без пароля')
    @allure.description('Создания курьера, отправка запроса на его создание и запроса на авторизацию без пароля')
    def test_courier_login_with_empty_login(self, created_courier_credentials):
        login_data = helpers.create_login_data(created_courier_credentials)
        login_data['password'] = ''

        login_response = api.login_courier(login_data)

        assert login_response.status_code == 400
        assert login_response.json()["message"] == data.LOGIN_WITH_EMPTY_FIELD_ERROR_TEXT
