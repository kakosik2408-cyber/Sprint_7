import pytest
import requests
import allure
from data import DataGenerator
from url import Url


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с разными цветами")
    @allure.description("Тест создание заказа черным, серым, с двумя цветами, без указания цвета")
    @pytest.mark.parametrize("color_config, test_name", [
        (["BLACK"], "Черный цвет"),
        (["GREY"], "Серый цвет"),
        (["BLACK", "GREY"], "Оба цвета"),
        (None, "Без указания цвета")
    ])
    def test_create_order_with_different_colors(self, color_config, test_name):
        with allure.step(f"Тестовый сценарий: {test_name}"):
            with allure.step("Подготовка данных заказа"):
                order_data = DataGenerator.create_order_data(color_config)
            
            with allure.step("Отправка запроса на создание заказа"):
                response = requests.post(
                    Url.get_full_url(Url.CREATE_ORDER_ENDPOINT),
                    json=order_data
                )
            
            with allure.step("Валидация успешного создания заказа"):
                expected_response = DataGenerator.get_expected_response("ORDER_CREATE_SUCCESS")
                assert response.status_code == expected_response["status_code"], (
                    f"Ожидался код {expected_response['status_code']}, "
                    f"получен {response.status_code}"
                )
                
                response_data = response.json()
                assert "track" in response_data, (
                    f"В ответе отсутствует обязательное поле 'track'. "
                    f"Получен ответ: {response_data}"
                )
                assert isinstance(response_data["track"], int), (
                    f"Поле 'track' должно быть целым числом. "
                    f"Получено: {response_data['track']} "
                    f"(тип: {type(response_data['track']).__name__})"
                )
            
            with allure.step("Отмена тестового заказа"):
                track_number = response_data["track"]
                cancel_response = requests.put(
                    Url.get_full_url(Url.CANCEL_ORDER_ENDPOINT),
                    params={"track": track_number}
                )
                assert cancel_response.status_code == 200, "Не удалось отменить тестовый заказ"