import pytest
import requests
import allure
from url import Url 
from data import DataGenerator


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("TC-01: Проверка обязательных полей при создании курьера")
    @allure.description("Верификация валидации обязательных полей: логин, пароль, имя")
    @pytest.mark.parametrize("login, password, first_name, expected_status", [
        (None, "testpass123", DataGenerator.JSON_NULL, 400),
        (None, None, "Алексей", 400),
        (None, DataGenerator.JSON_NULL, None, 400),
        (None, "", "", 400),
        (DataGenerator.JSON_NULL, "securepass456", "Иван", 400),
        (DataGenerator.JSON_NULL, None, None, 400),
        (DataGenerator.JSON_NULL, DataGenerator.JSON_NULL, "", 400),
        (DataGenerator.JSON_NULL, "", DataGenerator.JSON_NULL, 400),
        (DataGenerator.FAKER.user_name(), "qwerty789", None, 400),  
        (DataGenerator.FAKER.user_name(), None, "", 400),
        (DataGenerator.FAKER.user_name(), DataGenerator.JSON_NULL, DataGenerator.JSON_NULL, 400),
        (DataGenerator.FAKER.user_name(), "", "Дмитрий", 400),
        ("", "password123", "", 400),
        ("", None, DataGenerator.JSON_NULL, 400),
        ("", DataGenerator.JSON_NULL, "Сергей", 400),
        ("", "", None, 400),
        (None, "mypassword", "Антон", 400),
        (None, DataGenerator.JSON_NULL, "", 400),
        (DataGenerator.JSON_NULL, "pass1234", None, 400),
        ("testuser", "", "Владимир", 400),
        (DataGenerator.FAKER.user_name(), "admin123", DataGenerator.JSON_NULL, 400),
        (DataGenerator.FAKER.user_name(), None, "Павел", 400),
        ("", "userpass567", DataGenerator.JSON_NULL, 400),
        ("", DataGenerator.JSON_NULL, None, 400)
    ])
    def test_validate_required_fields(self, login, password, first_name, expected_status):
        """Тест проверки обязательных полей с явным указанием ожидаемого статуса"""
        test_description = f"Логин: {login}, Пароль: {password}, Имя: {first_name}"
        
        with allure.step(f"Подготовка тестовых данных: {test_description}"):
            courier_data = DataGenerator.create_courier_data()
            courier_data = DataGenerator.modify_data(courier_data, "login", login)
            courier_data = DataGenerator.modify_data(courier_data, "password", password)
            courier_data = DataGenerator.modify_data(courier_data, "firstName", first_name)
        
        with allure.step("Отправка запроса на создание курьера"):
            response = requests.post(
                Url.get_full_url(Url.CREATE_COURIER_ENDPOINT),
                json=courier_data
            )
        
        with allure.step("Проверка ответа сервера"):
            assert response.status_code == expected_status, (
                f"Ожидался код {expected_status}, получен {response.status_code}"
            )

    @allure.title("TC-01.1: Проверка сообщения об ошибке при неполных данных")
    @allure.description("Верификация корректности сообщения об ошибке при отсутствии обязательных полей")
    @pytest.mark.parametrize("login, password, first_name", [
        (None, "testpass123", DataGenerator.JSON_NULL),
        (DataGenerator.FAKER.user_name(), None, ""),
        (DataGenerator.FAKER.user_name(), "qwerty789", None),
    ])
    def test_error_messages_for_missing_fields(self, login, password, first_name):
        """Тест проверки сообщений об ошибках при неполных данных"""
        courier_data = DataGenerator.create_courier_data()
        courier_data = DataGenerator.modify_data(courier_data, "login", login)
        courier_data = DataGenerator.modify_data(courier_data, "password", password)
        courier_data = DataGenerator.modify_data(courier_data, "firstName", first_name)
        
        response = requests.post(
            Url.get_full_url(Url.CREATE_COURIER_ENDPOINT),
            json=courier_data
        )
        
        expected_response = DataGenerator.get_expected_response("COURIER_CREATE_MISSING_DATA")
        assert response.status_code == expected_response["status_code"], (
            f"Ожидался код {expected_response['status_code']}, получен {response.status_code}"
        )
        assert response.json() == expected_response["body"], (
            f"Некорректное сообщение об ошибке. "
            f"Ожидалось: {expected_response['body']}, "
            f"Получено: {response.json()}"
        )

    @allure.title("TC-02: Успешная регистрация нового курьера")
    @allure.description("Позитивный сценарий создания уникального курьера")
    def test_successful_registration(self, create_and_delete_courier):
        """Тест успешной регистрации курьера с использованием фикстуры"""
        courier_data, courier_id = create_and_delete_courier
        
        with allure.step("Проверка успешного завершения операции"):
            assert courier_id is not None, "Курьер не был создан"
            
        with allure.step("Проверка возможности авторизации"):
            login_response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data={
                    "login": courier_data["login"],
                    "password": courier_data["password"]
                }
            )
            assert login_response.status_code == 200
            assert "id" in login_response.json()

    @allure.title("TC-03: Регистрация с уже существующим логином")
    @allure.description("Попытка регистрации курьера с занятым логином")
    def test_registration_with_existing_login(self, create_and_delete_courier):
        with allure.step("Первичная регистрация курьера"):
            courier_data, courier_id = create_and_delete_courier
            assert courier_id is not None, "Первичная регистрация не удалась"
        
        with allure.step("Подготовка данных с тем же логином"):
            duplicate_data = courier_data.copy()
            duplicate_data['password'] = DataGenerator.generate_courier_password()
            duplicate_data["firstName"] = DataGenerator.generate_courier_first_name()
        
        with allure.step("Повторная регистрация с тем же логином"):
            response = requests.post(
                Url.get_full_url(Url.CREATE_COURIER_ENDPOINT),
                json=duplicate_data
            )
            
            expected_response = DataGenerator.get_expected_response("COURIER_CREATE_DUPLICATE")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидалась ошибка конфликта ({expected_response['status_code']}), "
                f"получен код {response.status_code}"
            )
            assert response.json() == expected_response["body"], (
                f"Некорректное сообщение об ошибке"
            )

    @allure.title("TC-04: Регистрация дубликата курьера")
    @allure.description("Попытка создания двух идентичных курьеров")
    def test_duplicate_courier_registration(self, create_and_delete_courier):
        with allure.step("Создание первого экземпляра курьера"):
            courier_data, courier_id = create_and_delete_courier
            assert courier_id is not None, "Создание первого курьера не удалось"
        
        with allure.step("Попытка создания идентичной копии"):
            response = requests.post(
                Url.get_full_url(Url.CREATE_COURIER_ENDPOINT),
                json=courier_data
            )
            
            expected_response = DataGenerator.get_expected_response("COURIER_CREATE_DUPLICATE")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидалась ошибка дублирования ({expected_response['status_code']}), "
                f"получен код {response.status_code}"
            )
            assert response.json() == expected_response["body"], (
                f"Некорректное сообщение об ошибке"
            )