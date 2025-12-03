class Url:
    
    BASE_URL = 'https://qa-scooter.praktikum-services.ru/'
    
    @staticmethod
    def get_full_url(endpoint):
        """Получение полного URL путем конкатенации BASE_URL и endpoint"""
        return f'{Url.BASE_URL}{endpoint}'
    
    # POST - Создание курьера
    CREATE_COURIER_ENDPOINT = 'api/v1/courier'
    
    # POST - Авторизация курьера
    LOGIN_COURIER_ENDPOINT = 'api/v1/courier/login'
    
    # DELETE - Удаление курьера 
    DELETE_COURIER_ENDPOINT = 'api/v1/courier/'                  # +id 
    
    # POST - Cоздание заказа
    CREATE_ORDER_ENDPOINT = 'api/v1/orders'
    
    # GET - Получение списка заказов
    GET_ORDERS_LIST_ENDPOINT = 'api/v1/orders'
    
    # GET - Получение заказа по номеру
    GET_ORDER_BY_TRACK_ENDPOINT = 'api/v1/orders/track'
    
    # PUT - Отмена заказа
    CANCEL_ORDER_ENDPOINT = 'api/v1/orders/cancel'
    
    # PUT - Принятие заказа 
    ACCEPT_ORDER_ENDPOINT = 'api/v1/orders/accept'               # +id