"""Консольне меню інтернет-магазину."""

import re
from decimal import Decimal

from . import services
from .models import Product

MENU = (
    "1 Додати   2 Список   3 Вартість залишків   4 Пошук\n"
    "5 Категорія   6 Найдорожчий товар   0 Вихід"
)


def read_text(prompt: str) -> str:
    value = input(prompt).strip()
    if not value:
        raise ValueError("Поле не може бути порожнім.")
    return value


def read_product() -> Product:
    name = read_text("Назва: ")
    category = read_text("Категорія: ")
    price = read_text("Ціна, грн: ").replace(",", ".")
    if not re.fullmatch(r"[0-9]{1,12}([.][0-9]{1,2})?", price):
        raise ValueError("Укажіть ціну від 0 до 999999999999,99 грн.")
    quantity = read_text("Кількість: ")
    if not re.fullmatch(r"[0-9]{1,10}", quantity):
        raise ValueError("Потрібне ціле число від 0 до 9999999999.")
    return Product(name, category, Decimal(price), int(quantity))


def show(products: list[Product]) -> None:
    if not products:
        print("Товарів не знайдено.")
    for p in products:
        print(f"{p.name} | {p.category} | {p.price:.2f} грн | {p.quantity} шт.")


def main() -> None:
    products: list[Product] = []
    print("Інтернет-магазин")
    print(MENU)
    while True:
        try:
            command = input("Дія (m — меню): ").strip()
            if command == "0":
                break
            elif command == "1":
                services.add_product(products, read_product())
                print("Товар додано.")
            elif command == "2":
                show(products)
            elif command == "3":
                total = services.stock_value(products)
                print(f"Вартість залишків: {total:.2f} грн")
            elif command == "4":
                query = read_text("Частина назви: ")
                show(services.search(products, query))
            elif command == "5":
                category = read_text("Категорія: ")
                show(services.by_category(products, category))
            elif command == "6":
                item = services.most_expensive(products)
                show([item] if item else [])
            elif command == "m":
                print(MENU)
            else:
                print("Невідома команда.")
        except ValueError as error:
            print(f"Помилка: {error}")
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == "__main__":
    main()
