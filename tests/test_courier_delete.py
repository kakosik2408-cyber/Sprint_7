import requests
import allure
from url import Url 
from data import DataGenerator


@allure.feature("Удаление курьера")
class TestDeleteCourier:

    @allure.title("TC-23: Удаление курьера без указания идентификатора")
    @allure.description("Верификация обработки запроса на удаление без обязательного параметра ID")
    def test_delete_courier_without_identifier(self):
        with allure.step("Отправка DELETE-запроса без указания ID курьера"):
            endpoint_url = Url.get_full_url(Url.DELETE_COURIER_ENDPOINT[:-1])
            response = requests.delete(endpoint_url)
        
        with allure.step("Валидация ответа с ошибкой"):
            assert response.status_code == 404, (
                f"Ожидался код 404, получен {response.status_code}"
            )


    @allure.title("TC-24: Удаление курьера с несуществующим идентификатором")
    @allure.description("Верификация обработки запроса на удаление с некорректным ID курьера")
    def test_delete_courier_with_nonexistent_identifier(self):
        with allure.step("Подготовка тестовых данных с несуществующим ID"):
            nonexistent_id = "3000000"
        
        with allure.step("Отправка DELETE-запроса с некорректным ID"):
            response = requests.delete(
                Url.get_full_url(Url.DELETE_COURIER_ENDPOINT + nonexistent_id)
            )
        
        with allure.step("Валидация ответа с ошибкой 'Не найдено'"):
            expected_response = DataGenerator.get_expected_response("COURIER_DELETE_NOT_FOUND")
            assert response.status_code == expected_response["status_code"], (
                f"Ожидался код {expected_response['status_code']}, получен {response.status_code}"
            )
            assert response.json() == expected_response["body"], "Некорректное сообщение об ошибке"