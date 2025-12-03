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
    
    EXPECTED_RESPONSES = {
        "COURIER_CREATE_SUCCESS": {
            "status_code": 201,
            "body": {"ok": True}
        },
        "COURIER_CREATE_MISSING_DATA": {
            "status_code": 400,
            "body": {
                "code": 400,
                "message": "Недостаточно данных для создания учетной записи"
            }
        },
        "COURIER_CREATE_DUPLICATE": {
            "status_code": 409,
            "body": {
                "code": 409,
                "message": "Этот логин уже используется"
            }
        },
        "COURIER_LOGIN_SUCCESS": {
            "status_code": 200,
            "body_has_id": True  
        },
        "COURIER_LOGIN_MISSING_DATA": {
            "status_code": 400,
            "body": {
                "code": 400,
                "message": "Недостаточно данных для входа"
            }
        },
        "COURIER_LOGIN_NOT_FOUND": {
            "status_code": 404,
            "body": {
                "code": 404,
                "message": "Учетная запись не найдена"
            }
        },
        "COURIER_DELETE_SUCCESS": {
            "status_code": 200,
            "body": {"ok": True}
        },
        "COURIER_DELETE_NOT_FOUND": {
            "status_code": 404,
            "body": {
                "code": 404,
                "message": "Курьера с таким id нет"
            }
        },
        "ORDER_CREATE_SUCCESS": {
            "status_code": 201,
            "body_has_track": True  
        },
        "ORDER_ACCEPT_SUCCESS": {
            "status_code": 200,
            "body": {"ok": True}
        },
        "ORDER_ACCEPT_MISSING_DATA": {
            "status_code": 400,
            "body": {
                "code": 400,
                "message": "Недостаточно данных для поиска"
            }
        },
        "ORDER_ACCEPT_COURIER_NOT_FOUND": {
            "status_code": 404,
            "body": {
                "code": 404,
                "message": "Курьера с таким id не существует"
            }
        },
        "ORDER_ACCEPT_ORDER_NOT_FOUND": {
            "status_code": 404,
            "body": {
                "code": 404,
                "message": "Заказа с таким id не существует"
            }
        },
        "ORDER_BY_TRACK_SUCCESS": {
            "status_code": 200,
            "body_has_order": True  
        },
        "ORDER_BY_TRACK_MISSING_DATA": {
            "status_code": 400,
            "body": {
                "code": 400,
                "message": "Недостаточно данных для поиска"
            }
        },
        "ORDER_BY_TRACK_NOT_FOUND": {
            "status_code": 404,
            "body": {
                "code": 404,
                "message": "Заказ не найден"
            }
        },
        "ORDERS_LIST_SUCCESS": {
            "status_code": 200,
            "body_has_orders": True  
        }
    }
    
    @classmethod
    def get_expected_response(cls, response_type):
        """Получение ожидаемого ответа по типу"""
        return cls.EXPECTED_RESPONSES.get(response_type)
    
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
    
    @classmethod
    def create_order_data(cls, color=None):
        """Создание данных для нового заказа"""
        order_data = cls.ORDER_TEMPLATE.copy()
        
        if color:
            if isinstance(color, list):
                order_data["color"] = color
            else:
                order_data["color"] = [color]
        
        return order_data