import requests
import allure
from url import Url 


@allure.feature("Удаление курьера")
class TestDeleteCourier:

    @allure.title("TC-13: Удаление курьера без указания идентификатора")
    @allure.description("Верификация обработки запроса на удаление без обязательного параметра ID")
    def test_delete_courier_without_identifier(self):
        with allure.step("Подготовка запроса на удаление без параметров"):
            request_data = {}
        
        with allure.step("Отправка DELETE-запроса без указания ID курьера"):
            # Удаляем последний символ '/' чтобы получить базовый endpoint без ID
            endpoint_url = f'{Url.BASE_URL}{Url.DELETE_COURIER_ENDPOINT[:-1]}'
            response = requests.delete(endpoint_url, json=request_data)
        
        with allure.step("Валидация ответа с ошибкой валидации"):
            assert response.status_code == 400, (
                f"Ожидалась ошибка валидации 400, получен код {response.status_code}"
            )
            assert response.json() == {
                "message": "Недостаточно данных для удаления курьера"
            }, (
                f'Некорректное сообщение об ошибке. '
                f'Ожидалось: {{"message": "Недостаточно данных для удаления курьера"}}, '
                f'Получено: {response.json()}'
            )


    @allure.title("TC-14: Удаление курьера с несуществующим идентификатором")
    @allure.description("Верификация обработки запроса на удаление с некорректным ID курьера")
    def test_delete_courier_with_nonexistent_identifier(self):
        with allure.step("Подготовка тестовых данных с несуществующим ID"):
            nonexistent_id = "3000000"
            request_data = {"id": nonexistent_id}
        
        with allure.step("Отправка DELETE-запроса с некорректным ID"):
            # Удаляем последний символ '/' чтобы получить базовый endpoint без ID
            endpoint_url = f'{Url.BASE_URL}{Url.DELETE_COURIER_ENDPOINT[:-1]}'
            response = requests.delete(endpoint_url, json=request_data)
        
        with allure.step("Валидация ответа с ошибкой 'Не найдено'"):
            assert response.status_code == 404, (
                f"Ожидалась ошибка 'Не найдено' 404, получен код {response.status_code}"
            )
            assert response.json() == {
                "message": "Курьера с таким id нет"
            }, (
                f'Некорректное сообщение об ошибке. '
                f'Ожидалось: {{"message": "Курьера с таким id нет"}}, '
                f'Получено: {response.json()}'
            )