import pytest
import requests
import allure
from url import Url 
from data import DataGenerator


@pytest.fixture
def create_order_with_details():
    """Фикстура создает заказ и возвращает его ID и track номер"""
    with allure.step("Создание тестового заказа"):
        order_data = DataGenerator.ORDER_TEMPLATE.copy()
        
        create_response = requests.post(
            f'{Url.BASE_URL}{Url.CREATE_ORDER_ENDPOINT}', 
            json=order_data
        )
        
        track_number = create_response.json()["track"]
        
        get_response = requests.get(
            f'{Url.BASE_URL}{Url.GET_ORDER_BY_TRACK_ENDPOINT}?t={track_number}'
        )
        order_id = get_response.json()["order"]['id']
        
        return order_id, track_number


@pytest.fixture
def create_order_with_track():
    """Фикстура создает заказ и возвращает track номер"""
    with allure.step("Создание тестового заказа"):
        order_data = DataGenerator.ORDER_TEMPLATE.copy()
        
        response = requests.post(
            f'{Url.BASE_URL}{Url.CREATE_ORDER_ENDPOINT}', 
            json=order_data
        )
        
        track_number = response.json()["track"]
    
    yield track_number
    
    with allure.step("Отмена тестового заказа"):
        requests.put(
            f'{Url.BASE_URL}{Url.CANCEL_ORDER_ENDPOINT}', 
            params={"track": track_number}
        )


@pytest.fixture
def get_order_by_track():
    """Фикстура получения заказа по track номеру"""
    def _get_order_by_track(track_number):
        with allure.step(f"Получение заказа по track номеру: {track_number}"):
            response = requests.get(
                f'{Url.BASE_URL}{Url.GET_ORDER_BY_TRACK_ENDPOINT}', 
                params={"t": track_number}
            )
            return response
    return _get_order_by_track


@pytest.fixture
def setup_courier(create_courier, get_courier_id):
    """Фикстура создает курьера и возвращает его ID"""
    with allure.step("Настройка тестового курьера"):
        create_response, courier_data = create_courier()
        courier_id = get_courier_id(courier_data)
        
        yield courier_id, courier_data
        
        with allure.step("Очистка тестовых данных курьера"):
            requests.delete(
                f'{Url.BASE_URL}{Url.DELETE_COURIER_ENDPOINT}{courier_id}'
            )


@pytest.fixture(scope="function")
def create_courier():
    """Фикстура для создания курьера"""
    def _create_courier(courier_data=None):
        with allure.step("Создание тестового курьера"):
            if courier_data is None:
                courier_data = DataGenerator.create_courier_data()
            response = requests.post(
                f'{Url.BASE_URL}{Url.CREATE_COURIER_ENDPOINT}', 
                json=courier_data
            )
            return response, courier_data
    return _create_courier


@pytest.fixture(scope="function")
def delete_courier():
    """Фикстура для удаления курьера по ID"""
    def _delete_courier(courier_data):
        with allure.step("Получение ID курьера для удаления"):
            login_response = requests.post(
                f'{Url.BASE_URL}{Url.LOGIN_COURIER_ENDPOINT}', 
                json=courier_data
            )
            courier_id = login_response.json()['id']
        
        with allure.step(f"Удаление курьера с ID: {courier_id}"):
            response = requests.delete(
                f'{Url.BASE_URL}{Url.DELETE_COURIER_ENDPOINT}{courier_id}'
            )
            return response
    return _delete_courier


@pytest.fixture(scope="function")
def get_courier_id():
    """Фикстура для получения ID курьера через авторизацию"""
    def _get_courier_id(courier_data):
        with allure.step("Получение ID курьера через авторизацию"):
            login_response = requests.post(
                f'{Url.BASE_URL}{Url.LOGIN_COURIER_ENDPOINT}', 
                json=courier_data
            )
            courier_id = login_response.json()['id']
            return courier_id
    return _get_courier_id


@pytest.fixture(scope="function")
def login_courier():
    """Фикстура для авторизации курьера"""
    def _login_courier(courier_data):
        with allure.step("Авторизация курьера"):
            response = requests.post(
                f'{Url.BASE_URL}{Url.LOGIN_COURIER_ENDPOINT}', 
                json=courier_data
            )
            return response
    return _login_courier