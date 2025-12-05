import allure
from url import Url 
import requests


@allure.feature("Получение заказа по номеру трека")
class TestGetOrderByTrack:

    @allure.title("TC-30: Получение заказа по валидному номеру трека")
    @allure.description("Верификация успешного получения информации о заказе по корректному трек-номеру")
    def test_retrieve_order_by_valid_track_number(self, create_order_with_track):
        with allure.step("Генерация тестового заказа и получение трек-номера"):
            track_number = create_order_with_track
        
        with allure.step("Запрос информации о заказе по трек-номеру"):
            response = requests.get(
                Url.get_full_url(Url.GET_ORDER_BY_TRACK_ENDPOINT),
                params={"t": track_number}
            )
        
        with allure.step("Валидация успешного получения данных заказа"):
            assert response.status_code == 200, (
                f"Ожидался код успешного выполнения 200, получен {response.status_code}. "
                f"Содержимое ответа: {response.text}"
            )
        
        with allure.step("Проверка структуры ответа"):
            response_data = response.json()
            assert 'order' in response_data, (
                f"В ответе отсутствует обязательное поле 'order'. "
                f"Полная структура ответа: {response_data}"
            )
            
            order_info = response_data["order"]
            assert 'track' in order_info, (
                f"В объекте заказа отсутствует поле 'track'. "
                f"Данные заказа: {order_info}"
            )
            
            assert order_info['track'] == track_number, (
                f"Трек-номер в ответе ({order_info['track']}) не совпадает с запрошенным ({track_number})"
            )


    @allure.title("TC-31: Получение заказа без указания номера трека")
    @allure.description("Верификация обработки запроса без обязательного параметра трек-номера")
    def test_retrieve_order_without_track_number(self):
        with allure.step("Отправка GET-запроса без параметра трек-номера"):
            response = requests.get(
                Url.get_full_url(Url.GET_ORDER_BY_TRACK_ENDPOINT)
            )
        
        with allure.step("Валидация ответа с ошибкой валидации"):
            assert response.status_code == 400, (
                f"Ожидался код 400, получен {response.status_code}. "
                f"Содержимое ответа: {response.text}"
            )

    @allure.title("TC-32: Получение заказа по несуществующему номеру трека")
    @allure.description("Верификация обработки запроса с некорректным трек-номером")
    def test_retrieve_order_with_invalid_track_number(self):
        with allure.step("Подготовка несуществующего трек-номера"):
            invalid_track_number = 10000000
        
        with allure.step("Отправка GET-запроса с некорректным трек-номером"):
            response = requests.get(
                Url.get_full_url(Url.GET_ORDER_BY_TRACK_ENDPOINT),
                params={"t": invalid_track_number}
            )
        
        with allure.step("Валидация ответа с ошибкой 'Не найдено'"):
            assert response.status_code == 404, (
                f"Ожидалась ошибка 'Не найдено' 404, получен код {response.status_code}. "
                f"Содержимое ответа: {response.text}"
            )