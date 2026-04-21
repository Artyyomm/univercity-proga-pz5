"""
Пакет grocery_ordering — система заказа продуктов на дом.

Содержит подпакеты и модули для работы с покупателями, магазинами и заказами.
"""

__version__ = "1.0.0"
__author__ = "Разработчик системы заказа продуктов"

# Экспорт ключевых классов для удобного импорта
from .models.customer import Customer
from .models.store import Store
from .models.order import Order

# Определение публичного API пакета
__all__ = ["Customer", "Store", "Order"]