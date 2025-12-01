import pytest
import allure
from data import DataGenerator


@allure.feature("Авторизация курьера")
class TestCourierLogin:

    @allure.title("TC-05: Успешная аутентификация курьера")
    @allure.description("Проверка корректной авторизации с валидными учетными данными")
    def test_successful_authentication(self, create_courier, get_courier_id, delete_courier, login_courier):
        with allure.step("Подготовка тестовых данных - создание курьера"):
            registration_response, courier_data = create_courier()
            assert registration_response.status_code == 201, "Регистрация курьера не удалась"
        
        with allure.step("Получение идентификатора курьера через аутентификацию"):
            courier_id = get_courier_id(courier_data)
        
        with allure.step("Выполнение процедуры аутентификации"):
            auth_response = login_courier(courier_data)
            assert auth_response.status_code == 200, f"Ожидался код 200, получен {auth_response.status_code}"
            assert auth_response.json()['id'] == courier_id, (
                f"Идентификатор в ответе ({auth_response.json()['id']}) не совпадает с ожидаемым ({courier_id})"
            )
        
        with allure.step("Очистка тестовых данных - удаление курьера"):
            cleanup_response = delete_courier(courier_data)
            assert cleanup_response.status_code == 200, "Ошибка при удалении тестовых данных"


    @allure.title("TC-06: Аутентификация с некорректным логином")
    @allure.description("Верификация обработки несуществующего логина при авторизации")
    def test_authentication_with_invalid_login(self, create_courier, delete_courier, login_courier):
        with allure.step("Создание тестового курьера"):
            _, original_data = create_courier()
        
        with allure.step("Модификация данных - замена логина на несуществующий"):
            modified_data = original_data.copy()
            modified_data["login"] = DataGenerator.generate_courier_login()
        
        with allure.step("Попытка аутентификации с неверными учетными данными"):
            auth_response = login_courier(modified_data)
            assert auth_response.status_code == 404, (
                f"Ожидалась ошибка 'Не найдено' (404), получен код {auth_response.status_code}"
            )
            assert auth_response.json() == {
                "code": 404, 
                "message": "Учетная запись не найдена"
            }, "Некорректное сообщение об ошибке"
        
        with allure.step("Удаление тестового курьера"):
            delete_courier(original_data)


    @allure.title("TC-07: Аутентификация с некорректным паролем")
    @allure.description("Верификация обработки неверного пароля при авторизации")
    def test_authentication_with_invalid_password(self, create_courier, delete_courier, login_courier):
        with allure.step("Создание тестового курьера"):
            _, original_data = create_courier()
        
        with allure.step("Модификация данных - замена пароля"):
            modified_data = original_data.copy()
            modified_data["password"] = DataGenerator.generate_courier_password()
        
        with allure.step("Попытка аутентификации с неверным паролем"):
            auth_response = login_courier(modified_data)
            assert auth_response.status_code == 404, (
                f"Ожидалась ошибка 'Не найдено' (404), получен код {auth_response.status_code}"
            )
            assert auth_response.json() == {
                "code": 404, 
                "message": "Учетная запись не найдена"
            }, "Некорректное сообщение об ошибке"
        
        with allure.step("Удаление тестового курьера"):
            delete_courier(original_data)


    @allure.title("TC-08: Аутентификация с неверными логином и паролем")
    @allure.description("Верификация обработки полностью неверных учетных данных")
    def test_authentication_with_invalid_credentials(self, create_courier, delete_courier, login_courier):
        with allure.step("Создание тестового курьера"):
            _, original_data = create_courier()
        
        with allure.step("Полная замена учетных данных"):
            modified_data = original_data.copy()
            modified_data["login"] = DataGenerator.generate_courier_login()
            modified_data["password"] = DataGenerator.generate_courier_password()
        
        with allure.step("Попытка аутентификации с полностью неверными данными"):
            auth_response = login_courier(modified_data)
            assert auth_response.status_code == 404, (
                f"Ожидалась ошибка 'Не найдено' (404), получен код {auth_response.status_code}"
            )
            assert auth_response.json() == {
                "code": 404, 
                "message": "Учетная запись не найдена"
            }, "Некорректное сообщение об ошибке"
        
        with allure.step("Удаление тестового курьера"):
            delete_courier(original_data)


    @allure.title("TC-09: Проверка обязательных полей при аутентификации")
    @allure.description("Верификация валидации обязательных полей при авторизации")
    @pytest.mark.parametrize("login, password", [
        (None, "valid_password"),
        ("valid_login", None),
        (None, None),
    ])
    def test_authentication_missing_required_fields(self, login, password, create_courier, delete_courier, login_courier):
        test_description = f"Логин: {login}, Пароль: {password}"
        
        with allure.step(f"Подготовка тестовых данных: {test_description}"):
            _, original_data = create_courier()
            
            auth_data = original_data.copy()
            del auth_data["firstName"]
            
            if login is not None:
                auth_data = DataGenerator.modify_data(auth_data, "login", login)
            if password is not None:
                auth_data = DataGenerator.modify_data(auth_data, "password", password)
        
        with allure.step("Попытка аутентификации с неполными данными"):
            auth_response = login_courier(auth_data)
            assert auth_response.status_code == 400, (
                f"Ожидалась ошибка валидации (400), получен код {auth_response.status_code}"
            )
            assert auth_response.json() == {
                "code": 400,
                "message": "Недостаточно данных для входа"
            }, "Некорректное сообщение об ошибке"
        
        with allure.step("Очистка тестовых данных"):
            delete_courier(original_data)


    @allure.title("TC-10: Аутентификация с граничными значениями полей")
    @allure.description("Верификация обработки пустых строк и null значений при авторизации")
    @pytest.mark.parametrize("login, password", DataGenerator.INVALID_AUTH_PARAMETERS)
    def test_authentication_edge_cases(self, login, password, create_courier, delete_courier, login_courier):
        test_description = f"Логин: {login}, Пароль: {password}"
        
        with allure.step(f"Подготовка тестовых данных: {test_description}"):
            _, original_data = create_courier()
            
            auth_data = original_data.copy()
            del auth_data["firstName"]
            
            auth_data = DataGenerator.modify_data(auth_data, "login", login)
            auth_data = DataGenerator.modify_data(auth_data, "password", password)
        
        with allure.step("Попытка аутентификации с граничными значениями"):
            auth_response = login_courier(auth_data)
            assert auth_response.status_code == 400, (
                f"Ожидалась ошибка валидации (400), получен код {auth_response.status_code}"
            )
            assert auth_response.json() == {
                "code": 400,
                "message": "Недостаточно данных для входа"
            }, "Некорректное сообщение об ошибке"
        
        with allure.step("Очистка тестовых данных"):
            delete_courier(original_data)