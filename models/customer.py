import random
from datetime import datetime

class Customer:
    """
    Класс, представляющий покупателя сервиса доставки продуктов.

    Атрибуты:
        first_name (str): Имя
        last_name (str): Фамилия
        patronymic (str): Отчество
        delivery_address (str): Адрес доставки
        account_balance (float): Состояние денежного счёта
        bonus_points (int): Бонусные баллы (0–1000)
        delivery_date (datetime): Желаемая дата доставки
        x (float): Координата X местоположения
        y (float): Координата Y местоположения
    """

    def __init__(self, first_name, last_name, patronymic, delivery_address,
                 account_balance, delivery_date, x, y):
        self.first_name = first_name
        self.last_name = last_name
        self.patronymic = patronymic
        self.delivery_address = delivery_address
        self.account_balance = account_balance
        self.bonus_points = random.randint(0, 1000)
        self.delivery_date = delivery_date
        self.x = x
        self.y = y
        self.requested_products = []

    def get_total_available_funds(self):
        """Возвращает предельное количество денежных средств с учётом счёта и бонусных баллов."""
        return self.account_balance + self.bonus_points

    def get_full_name(self):
        """Возвращает ФИО покупателя."""
        return f"{self.last_name} {self.first_name} {self.patronymic}"

    def __str__(self):
        """Строковое представление покупателя."""
        return (f"Покупатель: {self.get_full_name()}\n"
                f"Адрес: {self.delivery_address}\n"
                f"Баланс: {self.account_balance:.2f} руб.\n"
                f"Бонусные баллы: {self.bonus_points}\n"
                f"Дата доставки: {self.delivery_date.strftime('%d.%m.%Y')}\n"
                f"Координаты: ({self.x}, {self.y})")