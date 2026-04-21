from datetime import datetime
from models import Customer, Store, Order


def create_sample_stores():
    """Создаёт массив из 5 тестовых магазинов."""
    stores = [
        Store(
            name="Продукты 24",
            products=["Молоко", "Хлеб", "Яйца", "Сыр"],
            prices=[80.0, 45.0, 120.0, 350.0],
            x=100, y=200
        ),
        Store(
            name="Свежий Ряд",
            products=["Молоко", "Масло", "Колбаса", "Чай"],
            prices=[90.0, 150.0, 400.0, 200.0],
            x=500, y=600
        ),
        Store(
            name="Мини-Маркет",
            products=["Хлеб", "Вода", "Шоколад", "Кофе"],
            prices=[40.0, 60.0, 100.0, 300.0],
            x=1500, y=1500
        ),
        Store(
            name="Эко-Лавка",
            products=["Яблоки", "Огурцы", "Помидоры", "Молоко"],
            prices=[120.0, 90.0, 110.0, 100.0],
            x=300, y=400
        ),
        Store(
            name="У Дома",
            products=["Соль", "Сахар", "Мука", "Яйца"],
            prices=[30.0, 50.0, 70.0, 110.0],
            x=50, y=100
        )
    ]
    return stores


def input_customer_data():
    """Вводит данные покупателя с консоли."""
    print("\n" + "=" * 50)
    print("ВВОД ДАННЫХ ПОКУПАТЕЛЯ")
    print("=" * 50)

    first_name = input("Имя: ").strip()
    last_name = input("Фамилия: ").strip()
    patronymic = input("Отчество: ").strip()
    delivery_address = input("Адрес доставки: ").strip()

    while True:
        try:
            account_balance = float(input("Баланс счёта (руб.): "))
            if account_balance >= 0:
                break
            print("Баланс не может быть отрицательным.")
        except ValueError:
            print("Введите корректное число.")

    while True:
        try:
            date_str = input("Дата доставки (ДД.ММ.ГГГГ): ").strip()
            delivery_date = datetime.strptime(date_str, '%d.%m.%Y')
            break
        except ValueError:
            print("Неверный формат даты. Используйте ДД.ММ.ГГГГ")

    while True:
        try:
            x = float(input("Координата X вашего местоположения: "))
            y = float(input("Координата Y вашего местоположения: "))
            break
        except ValueError:
            print("Введите корректные числовые координаты.")

    print("\nВведите названия продуктов через запятую.")
    print("Пример: Молоко, Хлеб, Яйца")
    products_input = input("Ваши продукты: ").strip()
    requested_products = [p.strip() for p in products_input.split(',') if p.strip()]

    customer = Customer(
        first_name=first_name,
        last_name=last_name,
        patronymic=patronymic,
        delivery_address=delivery_address,
        account_balance=account_balance,
        delivery_date=delivery_date,
        x=x,
        y=y
    )
    customer.requested_products = requested_products

    return customer


def print_available_stores(stores):
    """Выводит информацию о доступных магазинах."""
    print("\n" + "=" * 50)
    print("ДОСТУПНЫЕ МАГАЗИНЫ")
    print("=" * 50)
    for i, store in enumerate(stores, 1):
        print(f"\n{i}. {store}")


def suggest_alternatives(customer, stores, requested_product):
    """Предлагает альтернативные товары из тех же категорий."""
    print(f"\nТовар '{requested_product}' недоступен.")
    print("Попробуйте другие продукты из ближайших магазинов:")
    for store in stores:
        if store.calculate_distance(customer.x, customer.y) < 1000:
            available = store.get_available_products()
            if available:
                print(f"  - {store.name}: {', '.join(available[:3])}")


def main():
    """Точка входа в программу."""
    stores = create_sample_stores()
    print_available_stores(stores)

    customer = input_customer_data()

    print(f"\nВаша платёжеспособность: {customer.get_total_available_funds():.2f} руб.")
    print(f"Начислено бонусов: {customer.bonus_points}")

    order = Order()

    success = False
    for store in stores:
        if order.place_order(customer, store):
            success = True
            print(f"\nЗаказ успешно оформлен в магазине '{store.name}'!")
            break

    order.print_order_info(success)

    if not success and customer.requested_products:
        for product in customer.requested_products:
            suggest_alternatives(customer, stores, product)

    print("\n" + "=" * 50)
    print("ОБНОВЛЁННЫЕ ДАННЫЕ")
    print("=" * 50)
    print(f"\n{customer}")

    print("\nСостояние магазинов после обработки:")
    for store in stores:
        print(f"\n- {store.name}: доступные товары — {store.get_available_products() or 'нет'}")


if __name__ == "__main__":
    main()