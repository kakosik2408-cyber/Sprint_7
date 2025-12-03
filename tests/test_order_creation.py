import pytest
import requests
import allure
from data import DataGenerator
from url import Url


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("TC-12: Создание заказа с черным цветом")
    def test_create_order_with_black_color(self):
        self._create_order_test(["BLACK"], "Черный цвет")

    @allure.title("TC-13: Создание заказа с серым цветом")
    def test_create_order_with_grey_color(self):
        self._create_order_test(["GREY"], "Серый цвет")

    @allure.title("TC-14: Создание заказа с обоими цветами")
    def test_create_order_with_both_colors(self):
        self._create_order_test(["BLACK", "GREY"], "Оба цвета")

    @allure.title("TC-15: Создание заказа без указания цвета")
    def test_create_order_without_color(self):
        self._create_order_test(None, "Без указания цвета")

    def _create_order_test(self, color_config, test_name):
        """Вспомогательный метод для создания заказа"""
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