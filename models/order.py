class Order:
    """
    Класс, представляющий заказ продуктов.

    Атрибуты:
        store_name (str): Название магазина
        customer_full_name (str): ФИО покупателя
        delivery_address (str): Адрес доставки
        products (list): Список заказанных продуктов
        total_cost (float): Стоимость заказа
    """

    def __init__(self):
        self.store_name = None
        self.customer_full_name = None
        self.delivery_address = None
        self.products = []
        self.total_cost = 0.0

    def check_products_availability(self, requested_products, store):
        """Проверяет, есть ли запрошенные продукты в магазине."""
        for product in requested_products:
            if not store.has_product(product):
                return False
        return True

    def check_distance(self, customer, store):
        """Проверяет, что расстояние между покупателем и магазином < 1000."""
        distance = store.calculate_distance(customer.x, customer.y)
        return distance < 1000

    def place_order(self, customer, store):
        """Осуществляет оформление заказа."""
        if not self.check_products_availability(customer.requested_products, store):
            return False

        if not self.check_distance(customer, store):
            return False

        total = 0
        for product in customer.requested_products:
            price = store.get_product_price(product)
            if price is None:
                return False
            total += price

        if customer.get_total_available_funds() < total:
            return False

        self.store_name = store.name
        self.customer_full_name = customer.get_full_name()
        self.delivery_address = customer.delivery_address
        self.products = customer.requested_products.copy()
        self.total_cost = total

        for product in customer.requested_products:
            store.purchase_product(product)

        if customer.account_balance >= total:
            customer.account_balance -= total
        else:
            remaining = total - customer.account_balance
            customer.account_balance = 0
            customer.bonus_points -= remaining

        return True

    def print_order_info(self, success=True):
        """Выводит информацию о заказе."""
        if success and self.products:
            print("\n" + "=" * 50)
            print("ЗАКАЗ ОФОРМЛЕН УСПЕШНО")
            print("=" * 50)
            print(f"Магазин: {self.store_name}")
            print(f"Покупатель: {self.customer_full_name}")
            print(f"Адрес доставки: {self.delivery_address}")
            print(f"Товары: {', '.join(self.products)}")
            print(f"Итого к оплате: {self.total_cost:.2f} руб.")
            print("=" * 50)
        else:
            print("\nЗаказ не может быть оформлен.")
            print("Возможные причины:")
            print("  - Товары отсутствуют в магазине")
            print("  - Магазин находится слишком далеко (>1000 м)")
            print("  - Недостаточно средств (счёт + бонусы)")

    def __str__(self):
        """Строковое представление заказа."""
        return (f"Заказ в {self.store_name}\n"
                f"Для: {self.customer_full_name}\n"
                f"Товары: {self.products}\n"
                f"Сумма: {self.total_cost:.2f} руб.")