"""Операції над списком товарів."""

from decimal import Decimal

from .models import Product


def add_product(products: list[Product], product: Product) -> None:
    products.append(product)


def stock_value(products: list[Product]) -> Decimal:
    return sum((p.price * p.quantity for p in products), Decimal("0"))


def search(products: list[Product], query: str) -> list[Product]:
    key = query.strip().casefold()
    return [p for p in products if key in p.name.casefold()]


def by_category(products: list[Product], category: str) -> list[Product]:
    key = category.strip().casefold()
    return [p for p in products if p.category.casefold() == key]


def most_expensive(products: list[Product]) -> Product | None:
    return max(products, key=lambda p: p.price, default=None)
