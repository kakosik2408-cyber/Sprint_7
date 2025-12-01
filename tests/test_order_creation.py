import pytest
import requests
import allure
from data import DataGenerator
from url import Url


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("TC-11: Создание заказа с различными вариантами цветов")
    @allure.description("Верификация создания заказов с разными комбинациями цветов самокатов")
    @pytest.mark.parametrize("color_config", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ], ids=[
        "Черный самокат",
        "Серый самокат", 
        "Два цвета",
        "Без указания цвета"
    ])
    def test_order_creation_with_different_colors(self, color_config):
        test_scenario = f"Цветовая конфигурация: {color_config}"
        
        with allure.step(f"Тестовый сценарий: {test_scenario}"):
            with allure.step("Подготовка данных заказа"):
                order_data = DataGenerator.ORDER_TEMPLATE.copy()
                if color_config:  
                    order_data["color"] = color_config
            
            with allure.step("Отправка запроса на создание заказа"):
                response = requests.post(
                    f'{Url.BASE_URL}{Url.CREATE_ORDER_ENDPOINT}', 
                    json=order_data
                )
            
            with allure.step("Валидация успешного создания заказа"):
                assert response.status_code == 201, (
                    f"Ожидался код успешного создания 201, получен {response.status_code}"
                )
            
            with allure.step("Проверка структуры ответа"):
                response_data = response.json()
                assert "track" in response_data, (
                    f"В ответе отсутствует обязательное поле 'track'. Получен ответ: {response_data}"
                )
                assert isinstance(response_data["track"], int), (
                    f"Поле 'track' должно быть целым числом. Получено: {response_data['track']} (тип: {type(response_data['track']).__name__})"
                )
            
            with allure.step("Отмена тестового заказа"):
                track_number = response_data["track"]
                cancel_response = requests.put(
                    f'{Url.BASE_URL}{Url.CANCEL_ORDER_ENDPOINT}', 
                    params={"track": track_number}
                )
                assert cancel_response.status_code == 200, "Не удалось отменить тестовый заказ"