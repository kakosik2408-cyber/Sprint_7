import pytest
import requests
import allure
from url import Url 
from data import DataGenerator


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("TC-01: Проверка обязательных полей при создании курьера")
    @allure.description("Верификация валидации обязательных полей: логин, пароль, имя")
    @pytest.mark.parametrize("login, password, first_name", DataGenerator.COURIER_TEST_DATA_SET)
    def test_validate_required_fields(self, login, password, first_name):
        test_description = f"Логин: {login}, Пароль: {password}, Имя: {first_name}"
        
        with allure.step(f"Подготовка тестовых данных: {test_description}"):
            courier_data = DataGenerator.create_courier_data()
            courier_data = DataGenerator.modify_data(courier_data, "login", login)
            courier_data = DataGenerator.modify_data(courier_data, "password", password)
            courier_data = DataGenerator.modify_data(courier_data, "firstName", first_name)
        
        with allure.step("Отправка запроса на создание курьера"):
            response = requests.post(
                f'{Url.BASE_URL}{Url.CREATE_COURIER_ENDPOINT}', 
                json=courier_data
            )
        
        with allure.step("Проверка ответа сервера"):
            assert response.status_code == 400, (
                f"Ожидался код ошибки 400, получен {response.status_code}"
            )
            assert response.json() == {
                "code": 400,
                "message": "Недостаточно данных для создания учетной записи"
            }, f'Некорректное сообщение об ошибке: {response.json()}'


    @allure.title("TC-02: Успешная регистрация нового курьера")
    @allure.description("Позитивный сценарий создания уникального курьера")
    def test_successful_registration(self, create_courier, delete_courier):
        with allure.step("Регистрация нового курьера в системе"):
            response, courier_data = create_courier()
        
        with allure.step("Проверка успешного завершения операции"):
            assert response.status_code == 201, f"Ожидался код 201, получен {response.status_code}"
            assert response.json() == {'ok': True}, f'Ожидался подтверждающий ответ, получен {response.json()}'
        
        with allure.step("Очистка тестовых данных - удаление курьера"):
            delete_response = delete_courier(courier_data)
            assert delete_response.status_code == 200, f"Ошибка при удалении, код: {delete_response.status_code}"


    @allure.title("TC-03: Регистрация с уже существующим логином")
    @allure.description("Попытка регистрации курьера с занятым логином")
    def test_registration_with_existing_login(self, create_courier, delete_courier):
        with allure.step("Первичная регистрация курьера"):
            first_response, original_data = create_courier()
            assert first_response.status_code == 201, "Первичная регистрация не удалась"
        
        with allure.step("Подготовка данных с тем же логином"):
            duplicate_data = original_data.copy()
            duplicate_data['password'] = DataGenerator.generate_courier_password()
            duplicate_data["firstName"] = DataGenerator.generate_courier_first_name()
        
        with allure.step("Повторная регистрация с тем же логином"):
            second_response, _ = create_courier(courier_data=duplicate_data)
            assert second_response.status_code == 409, (
                f"Ожидалась ошибка конфликта (409), получен код {second_response.status_code}"
            )
        
        with allure.step("Удаление тестового курьера"):
            delete_courier(original_data)


    @allure.title("TC-04: Регистрация дубликата курьера")
    @allure.description("Попытка создания двух идентичных курьеров")
    def test_duplicate_courier_registration(self, create_courier, delete_courier):
        with allure.step("Создание первого экземпляра курьера"):
            first_response, courier_data = create_courier()
            assert first_response.status_code == 201, "Создание первого курьера не удалось"
        
        with allure.step("Попытка создания идентичной копии"):
            duplicate_response, _ = create_courier(courier_data=courier_data)
            assert duplicate_response.status_code == 409, (
                f"Ожидалась ошибка дублирования (409), получен код {duplicate_response.status_code}"
            )
        
        with allure.step("Удаление созданного курьера"):
            delete_response = delete_courier(courier_data)
            assert delete_response.status_code == 200, "Ошибка при удалении курьера"