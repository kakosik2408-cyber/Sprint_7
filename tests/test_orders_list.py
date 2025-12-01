import requests
import allure
from url import Url


@allure.feature("Получение списка заказов")
class TestOrdersList:

    @allure.title("TC-12: Получение полного списка заказов")
    @allure.description("Верификация корректного получения перечня всех существующих заказов")
    def test_retrieve_orders_list(self):
        with allure.step("Отправка GET-запроса для получения списка заказов"):
            response = requests.get(
                f'{Url.BASE_URL}{Url.GET_ORDERS_LIST_ENDPOINT}'
            )
        
        with allure.step("Валидация успешного выполнения запроса"):
            assert response.status_code == 200, (
                f"Ожидался код успешного выполнения 200, получен {response.status_code}"
            )
        
        with allure.step("Проверка структуры ответа"):
            response_data = response.json()
            
            with allure.step("Проверка наличия поля 'orders' в ответе"):
                assert "orders" in response_data, (
                    "В ответе отсутствует обязательное поле 'orders'. "
                    f"Полученная структура ответа: {response_data}"
                )
            
            with allure.step("Проверка типа данных поля 'orders'"):
                assert isinstance(response_data["orders"], list), (
                    f"Поле 'orders' должно быть списком, получен тип: {type(response_data['orders']).__name__}"
                )
            
            with allure.step("Дополнительная проверка содержимого списка заказов"):
                if len(response_data["orders"]) > 0:
                    first_order = response_data["orders"][0]
                    assert "id" in first_order, "Первый заказ в списке не содержит поля 'id'"
                    assert "track" in first_order, "Первый заказ в списке не содержит поля 'track'"
                    assert "status" in first_order, "Первый заказ в списке не содержит поля 'status'"