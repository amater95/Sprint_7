import random
import string
import api
import random

from faker import Faker



def generate_new_courier_personal_data(empty_field=None):
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for _ in range(length))
        return random_string

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    courier_data = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    if empty_field is not None:
        courier_data[empty_field] = ''
    return courier_data


def create_login_data(courier_data):
    return {
        'login': courier_data['login'],
        'password': courier_data['password']
    }


def login_courier(courier_data):
    login_data = create_login_data(courier_data)
    login_response = api.login_courier(login_data)
    courier_id = login_response.json().get('id')
    return courier_id


def create_courier(register=False):
    courier_data = generate_new_courier_personal_data()
    if register:
        api.create_courier(courier_data)
    return courier_data


def delete_courier(courier_data):
    courier_id = login_courier(courier_data)
    api.delete_courier(courier_id)


def generate_order_data(color: list = ''):
    fake = Faker()

    order_body = {
        "name": fake.first_name(),
        "lastName": fake.last_name(),
        "address": fake.address(),
        "metroStation": random.randint(1, 30),
        "phone": fake.phone_number(),
        "rentTime": random.randint(1, 7),
        "deliveryDate": fake.date_between(start_date="today", end_date="+2y").strftime('%Y-%m-%d'),
        "comment": fake.sentence()
    }
    if color:
        order_body["color"] = color

    return order_body
