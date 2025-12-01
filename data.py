from faker import Faker


class DataGenerator:
    JSON_NULL = object()
    FAKER = Faker(locale='ru_RU')
    
    @classmethod
    def generate_courier_login(cls):
        """Генерация логина курьера"""
        return cls.FAKER.user_name()
    
    @classmethod
    def generate_courier_password(cls):
        """Генерация пароля курьера"""
        return cls.FAKER.password()
    
    @classmethod
    def generate_courier_first_name(cls):
        """Генерация имени курьера"""
        return cls.FAKER.first_name()
    
    @classmethod
    def create_courier_data(cls):
        """Создание данных для нового курьера"""
        return {
            "login": cls.generate_courier_login(),
            "password": cls.generate_courier_password(),
            "firstName": cls.generate_courier_first_name()
        }
    
    @classmethod
    def modify_data(cls, data_dict, field_key, new_value):
        """Модификация данных для тестирования граничных случаев"""
        modified_data = data_dict.copy()
        if new_value is None:
            del modified_data[field_key]
        elif new_value is cls.JSON_NULL:
            modified_data[field_key] = None
        else:
            modified_data[field_key] = new_value
        return modified_data
    
    # Тестовые данные для создания курьера с разными комбинациями
    COURIER_TEST_DATA_SET = [
        (None, "testpass123", JSON_NULL),
        (None, None, "Алексей"),
        (None, JSON_NULL, None),
        (None, "", ""),
        (JSON_NULL, "securepass456", "Иван"),
        (JSON_NULL, None, None),
        (JSON_NULL, JSON_NULL, ""),
        (JSON_NULL, "", JSON_NULL),
        (FAKER.user_name(), "qwerty789", None),
        (FAKER.user_name(), None, ""),
        (FAKER.user_name(), JSON_NULL, JSON_NULL),
        (FAKER.user_name(), "", "Дмитрий"),
        ("", "password123", ""),
        ("", None, JSON_NULL),
        ("", JSON_NULL, "Сергей"),
        ("", "", None),
        (None, "mypassword", "Антон"),
        (None, JSON_NULL, ""),
        (JSON_NULL, "pass1234", None),
        ("testuser", "", "Владимир"),
        (FAKER.user_name(), "admin123", JSON_NULL),
        (FAKER.user_name(), None, "Павел"),
        ("", "userpass567", JSON_NULL),
        ("", JSON_NULL, None)
    ]
    
    # Шаблон заказа
    ORDER_TEMPLATE = {
        "firstName": "Harry",
        "lastName": "Potter",
        "address": "Privet Drive, 4",
        "metroStation": 7,
        "phone": "+7 999 888 77 66",
        "rentTime": 3,
        "deliveryDate": "2024-12-31",
        "comment": "Expecto Patronum!"
    }
    
    # Невалидные параметры для авторизации
    INVALID_AUTH_PARAMETERS = [
        ("", "password123"),
        ("test_login", ""),
        ("", ""),
        (JSON_NULL, "secretpass"),
        ("admin_user", JSON_NULL),
        (JSON_NULL, JSON_NULL),
    ]