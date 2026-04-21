class Store:
    """
    Класс, представляющий продуктовый магазин.

    Атрибуты:
        name (str): Название магазина
        products (list): Массив наименований продуктов
        prices (list): Массив стоимости каждого продукта
        x (float): Координата X магазина
        y (float): Координата Y магазина
    """

    def __init__(self, name, products, prices, x, y):
        self.name = name
        self.products = products
        self.prices = prices
        self.x = x
        self.y = y
        self.availability = {prod: True for prod in products}

    def has_product(self, product_name):
        """Проверяет наличие продукта в магазине."""
        return (product_name in self.products and
                self.availability.get(product_name, False))

    def get_product_price(self, product_name):
        """Возвращает цену продукта или None, если не найден."""
        if product_name in self.products:
            idx = self.products.index(product_name)
            return self.prices[idx]
        return None

    def get_available_products(self):
        """Возвращает список доступных продуктов."""
        return [prod for prod in self.products if self.availability.get(prod)]

    def purchase_product(self, product_name):
        """Помечает продукт как купленный (недоступный)."""
        if self.has_product(product_name):
            self.availability[product_name] = False
            return True
        return False

    def calculate_distance(self, customer_x, customer_y):
        """Рассчитывает расстояние от магазина до точки с координатами."""
        return ((self.x - customer_x) ** 2 + (self.y - customer_y) ** 2) ** 0.5

    def __str__(self):
        """Строковое представление магазина."""
        products_str = ", ".join(self.get_available_products()) or "нет в наличии"
        return (f"Магазин: {self.name}\n"
                f"Продукты: {products_str}\n"
                f"Координаты: ({self.x}, {self.y})")