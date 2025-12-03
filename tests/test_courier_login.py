import pytest
import requests
import allure
from data import DataGenerator
from url import Url


@allure.feature("Авторизация курьера")
class TestCourierLogin:

    @allure.title("TC-05: Успешная аутентификация курьера")
    @allure.description("Проверка корректной авторизации с валидными учетными данными")
    def test_successful_authentication(self, create_and_delete_courier):
        """Тест успешной авторизации курьера с валидными данными"""
        with allure.step("Получение тестовых данных курьера"):
            courier_data, courier_id = create_and_delete_courier
            assert courier_id is not None, "Курьер не был создан"
        
        with allure.step("Выполнение процедуры аутентификации"):
            response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data={
                    "login": courier_data["login"],
                    "password": courier_data["password"]
                }
            )
        
        with allure.step("Валидация успешной авторизации"):
            expected_response = DataGenerator.get_expected_response("COURIER_LOGIN_SUCCESS")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидался код {expected_response['status_code']}, получен {response.status_code}"
            )
            assert "id" in response.json(), "В ответе отсутствует поле 'id'"
            assert response.json()["id"] == courier_id, (
                f"ID в ответе ({response.json()['id']}) не совпадает с ожидаемым ({courier_id})"
            )


    @allure.title("TC-06: Аутентификация с некорректным логином")
    @allure.description("Верификация обработки несуществующего логина при авторизации")
    def test_authentication_with_invalid_login(self, create_and_delete_courier):
        """Тест авторизации с неверным логином"""
        with allure.step("Создание тестового курьера"):
            courier_data, courier_id = create_and_delete_courier
            assert courier_id is not None, "Курьер не был создан"
        
        with allure.step("Модификация данных - замена логина на несуществующий"):
            modified_data = {
                "login": DataGenerator.generate_courier_login(),
                "password": courier_data["password"]
            }
        
        with allure.step("Попытка авторизации с неверными учетными данными"):
            response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data=modified_data
            )
        
        with allure.step("Валидация ответа с ошибкой"):
            expected_response = DataGenerator.get_expected_response("COURIER_LOGIN_NOT_FOUND")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидалась ошибка 'Не найдено' ({expected_response['status_code']}), "
                f"получен код {response.status_code}"
            )
            assert response.json() == expected_response["body"], "Некорректное сообщение об ошибке"


    @allure.title("TC-07: Аутентификация с некорректным паролем")
    @allure.description("Верификация обработки неверного пароля при авторизации")
    def test_authentication_with_invalid_password(self, create_and_delete_courier):
        """Тест авторизации с неверным паролем"""
        with allure.step("Создание тестового курьера"):
            courier_data, courier_id = create_and_delete_courier
            assert courier_id is not None, "Курьер не был создан"
        
        with allure.step("Модификация данных - замена пароля"):
            modified_data = {
                "login": courier_data["login"],
                "password": DataGenerator.generate_courier_password()
            }
        
        with allure.step("Попытка авторизации с неверным паролем"):
            response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data=modified_data
            )
        
        with allure.step("Валидация ответа с ошибкой"):
            expected_response = DataGenerator.get_expected_response("COURIER_LOGIN_NOT_FOUND")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидалась ошибка 'Не найдено' ({expected_response['status_code']}), "
                f"получен код {response.status_code}"
            )
            assert response.json() == expected_response["body"], "Некорректное сообщение об ошибке"


    @allure.title("TC-08: Аутентификация с неверными логином и паролем")
    @allure.description("Верификация обработки полностью неверных учетных данных")
    def test_authentication_with_invalid_credentials(self, create_and_delete_courier):
        """Тест авторизации с полностью неверными данными"""
        with allure.step("Создание тестового курьера"):
            courier_data, courier_id = create_and_delete_courier
            assert courier_id is not None, "Курьер не был создан"
        
        with allure.step("Полная замена учетных данных"):
            modified_data = {
                "login": DataGenerator.generate_courier_login(),
                "password": DataGenerator.generate_courier_password()
            }
        
        with allure.step("Попытка авторизации с полностью неверными данными"):
            response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data=modified_data
            )
        
        with allure.step("Валидация ответа с ошибкой"):
            expected_response = DataGenerator.get_expected_response("COURIER_LOGIN_NOT_FOUND")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидалась ошибка 'Не найдено' ({expected_response['status_code']}), "
                f"получен код {response.status_code}"
            )
            assert response.json() == expected_response["body"], "Некорректное сообщение об ошибке"


    @allure.title("TC-09: Авторизация без логина")
    @allure.description("Проверка ошибки при авторизации без указания логина")
    def test_authentication_without_login(self, create_and_delete_courier):
        """Тест авторизации без указания логина"""
        with allure.step("Создание тестового курьера"):
            courier_data, courier_id = create_and_delete_courier
            assert courier_id is not None, "Курьер не был создан"
        
        with allure.step("Подготовка данных без логина"):
            auth_data = {"password": courier_data["password"]}
        
        with allure.step("Попытка авторизации без логина"):
            response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data=auth_data
            )
        
        with allure.step("Валидация ответа с ошибкой валидации"):
            expected_response = DataGenerator.get_expected_response("COURIER_LOGIN_MISSING_DATA")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидалась ошибка валидации ({expected_response['status_code']}), "
                f"получен код {response.status_code}"
            )
            assert response.json() == expected_response["body"], "Некорректное сообщение об ошибке"


    @allure.title("TC-10: Авторизация без пароля")
    @allure.description("Проверка ошибки при авторизации без указания пароля")
    def test_authentication_without_password(self, create_and_delete_courier):
        """Тест авторизации без указания пароля"""
        with allure.step("Создание тестового курьера"):
            courier_data, courier_id = create_and_delete_courier
            assert courier_id is not None, "Курьер не был создан"
        
        with allure.step("Подготовка данных без пароля"):
            auth_data = {"login": courier_data["login"]}
        
        with allure.step("Попытка авторизации без пароля"):
            response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data=auth_data
            )
        
        with allure.step("Валидация ответа с ошибкой валидации"):
            expected_response = DataGenerator.get_expected_response("COURIER_LOGIN_MISSING_DATA")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидалась ошибка валидации ({expected_response['status_code']}), "
                f"получен код {response.status_code}"
            )
            assert response.json() == expected_response["body"], "Некорректное сообщение об ошибке"


    @allure.title("TC-11: Авторизация без логина и пароля")
    @allure.description("Проверка ошибки при полном отсутствии учетных данных")
    def test_authentication_without_credentials(self):
        """Тест авторизации без указания учетных данных"""
        with allure.step("Подготовка пустых данных"):
            auth_data = {}
        
        with allure.step("Попытка авторизации без данных"):
            response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data=auth_data
            )
        
        with allure.step("Валидация ответа с ошибкой валидации"):
            expected_response = DataGenerator.get_expected_response("COURIER_LOGIN_MISSING_DATA")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидалась ошибка валидации ({expected_response['status_code']}), "
                f"получен код {response.status_code}"
            )
            assert response.json() == expected_response["body"], "Некорректное сообщение об ошибке"


    @allure.title("TC-12: Аутентификация с граничными значениями полей")
    @allure.description("Верификация обработки пустых строк при авторизации")
    def test_authentication_with_empty_login(self, create_and_delete_courier):
        """Тест авторизации с пустым логином"""
        with allure.step("Создание тестового курьера"):
            courier_data, courier_id = create_and_delete_courier
            assert courier_id is not None, "Курьер не был создан"
        
        with allure.step("Подготовка данных с пустым логином"):
            auth_data = {
                "login": "",
                "password": courier_data["password"]
            }
        
        with allure.step("Попытка авторизации с пустым логином"):
            response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data=auth_data
            )
        
        with allure.step("Валидация ответа с ошибкой валидации"):
            expected_response = DataGenerator.get_expected_response("COURIER_LOGIN_MISSING_DATA")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидалась ошибка валидации ({expected_response['status_code']}), "
                f"получен код {response.status_code}"
            )
            assert response.json() == expected_response["body"], "Некорректное сообщение об ошибке"


    @allure.title("TC-13: Аутентификация с пустым паролем")
    @allure.description("Верификация обработки пустого пароля при авторизации")
    def test_authentication_with_empty_password(self, create_and_delete_courier):
        """Тест авторизации с пустым паролем"""
        with allure.step("Создание тестового курьера"):
            courier_data, courier_id = create_and_delete_courier
            assert courier_id is not None, "Курьер не был создан"
        
        with allure.step("Подготовка данных с пустым паролем"):
            auth_data = {
                "login": courier_data["login"],
                "password": ""
            }
        
        with allure.step("Попытка авторизации с пустым паролем"):
            response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data=auth_data
            )
        
        with allure.step("Валидация ответа с ошибкой валидации"):
            expected_response = DataGenerator.get_expected_response("COURIER_LOGIN_MISSING_DATA")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидалась ошибка валидации ({expected_response['status_code']}), "
                f"получен код {response.status_code}"
            )
            assert response.json() == expected_response["body"], "Некорректное сообщение об ошибке"


    @allure.title("TC-14: Аутентификация с пустыми логином и паролем")
    @allure.description("Верификация обработки полностью пустых данных при авторизации")
    def test_authentication_with_empty_credentials(self):
        """Тест авторизации с полностью пустыми данными"""
        with allure.step("Подготовка полностью пустых данных"):
            auth_data = {"login": "", "password": ""}
        
        with allure.step("Попытка авторизации с пустыми данными"):
            response = requests.post(
                Url.get_full_url(Url.LOGIN_COURIER_ENDPOINT),
                data=auth_data
            )
        
        with allure.step("Валидация ответа с ошибкой валидации"):
            expected_response = DataGenerator.get_expected_response("COURIER_LOGIN_MISSING_DATA")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидалась ошибка валидации ({expected_response['status_code']}), "
                f"получен код {response.status_code}"
            )
            assert response.json() == expected_response["body"], "Некорректное сообщение об ошибке"