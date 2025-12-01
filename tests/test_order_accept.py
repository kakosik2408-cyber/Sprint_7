import requests
import allure
from url import Url 


@allure.feature("Принятие заказа курьером")
class TestAcceptOrder:

    @allure.title("TC-15: Успешное принятие заказа курьером")
    @allure.description("Верификация корректного процесса назначения заказа курьеру")
    def test_successful_order_acceptance(self, create_order_with_details, setup_courier):
        with allure.step("Получение тестовых данных: заказ и курьер"):
            order_id, track_number = create_order_with_details
            courier_id, courier_data = setup_courier
        
        with allure.step("Выполнение запроса на принятие заказа"):
            response = requests.put(
                f'{Url.BASE_URL}{Url.ACCEPT_ORDER_ENDPOINT}/{order_id}',
                params={"courierId": courier_id}
            )
        
        with allure.step("Валидация успешного принятия заказа"):
            assert response.status_code == 200, (
                f"Ожидался код успешного выполнения 200, получен {response.status_code}"
            )
            assert response.json() == {'ok': True}, (
                f'Ожидался ответ подтверждения {{"ok": True}}, получен {response.json()}'
            )


    @allure.title("TC-16: Принятие заказа без указания идентификатора курьера")
    @allure.description("Верификация обработки запроса без обязательного параметра courierId")
    def test_accept_order_without_courier_identifier(self, create_order_with_details):
        with allure.step("Получение тестовых данных заказа"):
            order_id, track_number = create_order_with_details
        
        with allure.step("Отправка запроса на принятие заказа без ID курьера"):
            response = requests.put(
                f'{Url.BASE_URL}{Url.ACCEPT_ORDER_ENDPOINT}/{order_id}'
            )
        
        with allure.step("Валидация ответа с ошибкой валидации"):
            assert response.status_code == 400, (
                f"Ожидалась ошибка валидации 400, получен код {response.status_code}"
            )
            assert response.json() == {
                "message": "Недостаточно данных для поиска"
            }, (
                f'Некорректное сообщение об ошибке. '
                f'Ожидалось: {{"message": "Недостаточно данных для поиска"}}, '
                f'Получено: {response.json()}'
            )


    @allure.title("TC-17: Принятие заказа с некорректным идентификатором курьера")
    @allure.description("Верификация обработки запроса с несуществующим ID курьера")
    def test_accept_order_with_invalid_courier_identifier(self, create_order_with_details):
        with allure.step("Получение тестовых данных заказа"):
            order_id, track_number = create_order_with_details
        
        with allure.step("Отправка запроса с несуществующим ID курьера"):
            invalid_courier_id = 999999
            response = requests.put(
                f'{Url.BASE_URL}{Url.ACCEPT_ORDER_ENDPOINT}/{order_id}',
                params={"courierId": invalid_courier_id}
            )
        
        with allure.step("Валидация ответа с ошибкой 'Не найдено'"):
            assert response.status_code == 404, (
                f"Ожидалась ошибка 'Не найдено' 404, получен код {response.status_code}"
            )
            assert response.json() == {
                "message": "Курьера с таким id не существует"
            }, (
                f'Некорректное сообщение об ошибке. '
                f'Ожидалось: {{"message": "Курьера с таким id не существует"}}, '
                f'Получено: {response.json()}'
            )


    @allure.title("TC-18: Принятие заказа без указания идентификатора заказа")
    @allure.description("Верификация обработки запроса без обязательного параметра order_id в URL")
    def test_accept_order_without_order_identifier(self, setup_courier):
        with allure.step("Получение тестовых данных курьера"):
            courier_id, courier_data = setup_courier
        
        with allure.step("Отправка запроса на принятие заказа без ID заказа"):
            response = requests.put(
                f'{Url.BASE_URL}{Url.ACCEPT_ORDER_ENDPOINT}/',
                params={"courierId": courier_id}
            )
        
        with allure.step("Валидация ответа с ошибкой валидации"):
            assert response.status_code == 400, (
                f"Ожидалась ошибка валидации 400, получен код {response.status_code}"
            )
            assert response.json() == {
                "message": "Недостаточно данных для поиска"
            }, (
                f'Некорректное сообщение об ошибке. '
                f'Ожидалось: {{"message": "Недостаточно данных для поиска"}}, '
                f'Получено: {response.json()}'
            )


    @allure.title("TC-19: Принятие заказа с некорректным идентификатором заказа")
    @allure.description("Верификация обработки запроса с несуществующим ID заказа")
    def test_accept_order_with_invalid_order_identifier(self, setup_courier):
        with allure.step("Получение тестовых данных курьера"):
            courier_id, courier_data = setup_courier
        
        with allure.step("Отправка запроса с несуществующим ID заказа"):
            invalid_order_id = 888888
            response = requests.put(
                f'{Url.BASE_URL}{Url.ACCEPT_ORDER_ENDPOINT}/{invalid_order_id}',
                params={"courierId": courier_id}
            )
        
        with allure.step("Валидация ответа с ошибкой 'Не найдено'"):
            assert response.status_code == 404, (
                f"Ожидалась ошибка 'Не найдено' 404, получен код {response.status_code}"
            )
            assert response.json() == {
                "message": "Заказа с таким id не существует"
            }, (
                f'Некорректное сообщение об ошибке. '
                f'Ожидалось: {{"message": "Заказа с таким id не существует"}}, '
                f'Получено: {response.json()}'
            )