import pytest
import allure
import requests
from data import DataGenerator
from url import Url


@pytest.fixture
def create_and_delete_courier():
    """Фикстура для создания и автоматического удаления курьера"""
    courier_data = DataGenerator.create_courier_data()
    
    create_response = requests.post(
        Url.get_full_url(Url.CREATE_COURIER_ENDPOINT),
        json=courier_data  
    )
    
    courier_id = None
    if create_response.status_code == 201:
        login_response = requests.post(
            Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
            data={
                "login": courier_data["login"],
                "password": courier_data["password"]
            }
        )
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
    
    yield courier_data, courier_id
    
    if courier_id:
        requests.delete(
            Url.get_full_url(Url.DELETE_COURIER_ENDPOINT + str(courier_id))
        )


@pytest.fixture
def create_courier_only():
    """Фикстура только для создания курьера"""
    courier_data = DataGenerator.create_courier_data()
    
    response = requests.post(
        Url.get_full_url(Url.CREATE_COURIER_ENDPOINT),
        json=courier_data  
    )
    
    if response.status_code == 201:
        return courier_data
    return None


@pytest.fixture
def delete_courier():
    """Фикстура для удаления курьера по ID"""
    def _delete_courier(courier_data):
        with allure.step("Получение ID курьера для удаления"):
            login_response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data=courier_data  
            )
            courier_id = login_response.json()['id']
        
        with allure.step("Удаление курьера по ID"):
            response = requests.delete(
                Url.get_full_url(Url.DELETE_COURIER_ENDPOINT + str(courier_id))
            )
            return response
    return _delete_courier


@pytest.fixture
def get_courier_id():
    """Фикстура для получения ID курьера через авторизацию"""
    def _get_courier_id(courier_data):
        with allure.step("Получение ID курьера через авторизацию"):
            login_response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data=courier_data  
            )
            courier_id = login_response.json()['id']
            return courier_id
    return _get_courier_id


@pytest.fixture
def login_courier():
    """Фикстура для авторизации курьера"""
    def _login_courier(courier_data):
        with allure.step("Авторизация курьера"):
            response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data=courier_data  
            )
            return response
    return _login_courier


@pytest.fixture
def create_order_with_details():
    """Фикстура создает заказ и возвращает его ID и track номер"""
    with allure.step("Создание тестового заказа"):
        order_data = DataGenerator.ORDER_TEMPLATE.copy()
        
        create_response = requests.post(
            Url.get_full_url(Url.CREATE_ORDER_ENDPOINT),
            json=order_data
        )
        
        track_number = create_response.json()["track"]
        
        get_response = requests.get(
            Url.get_full_url(Url.GET_ORDER_BY_TRACK_ENDPOINT),
            params={"t": track_number}
        )
        order_id = get_response.json()["order"]['id']
        
        return order_id, track_number


@pytest.fixture
def create_order_with_track():
    """Фикстура создает заказ и возвращает track номер"""
    with allure.step("Создание тестового заказа"):
        order_data = DataGenerator.ORDER_TEMPLATE.copy()
        
        response = requests.post(
            Url.get_full_url(Url.CREATE_ORDER_ENDPOINT),
            json=order_data
        )
        
        track_number = response.json()["track"]
    
    yield track_number
    
    with allure.step("Отмена тестового заказа"):
        requests.put(
            Url.get_full_url(Url.CANCEL_ORDER_ENDPOINT),
            params={"track": track_number}
        )


@pytest.fixture
def get_order_by_track():
    """Фикстура получения заказа по track номеру"""
    def _get_order_by_track(track_number):
        with allure.step(f"Получение заказа по track номеру: {track_number}"):
            response = requests.get(
                Url.get_full_url(Url.GET_ORDER_BY_TRACK_ENDPOINT),
                params={"t": track_number}
            )
            return response
    return _get_order_by_track


@pytest.fixture
def setup_courier():
    """Фикстура создает курьера и возвращает его ID и данные"""
    courier_data = DataGenerator.create_courier_data()
    create_courier = requests.post(
        Url.get_full_url(Url.CREATE_COURIER_ENDPOINT),
        json=courier_data  
    )
    
    if create_courier.status_code != 201:
        yield None, None, None
        return
    
    login_response = requests.post(
        Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
        data={
            "login": courier_data["login"],
            "password": courier_data["password"]
        }
    )
    
    if login_response.status_code != 200:
        yield None, None, None
        return
    
    courier_id = login_response.json()["id"]
    
    yield courier_id, courier_data, courier_data
    
    with allure.step("Очистка тестовых данных курьера"):
        requests.delete(
            Url.get_full_url(Url.DELETE_COURIER_ENDPOINT + str(courier_id))
        )


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        allure.attach(
            f"Тест упал: {item.name}\nОшибка: {rep.longrepr}",
            name="Ошибка теста",
            attachment_type=allure.attachment_type.TEXT
        )