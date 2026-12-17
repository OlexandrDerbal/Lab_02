"""Дані демонстраційного каталогу."""

from decimal import Decimal

from .models import Product

SAMPLE = (
    ("Миша", "Техніка", "450.50", 4),
    ("Клавіатура", "Техніка", "1200", 1),
    ("Килимок", "Аксесуари", "150", 3),
    ("Навушники", "Аудіо", "850", 2),
    ("Колонки", "Аудіо", "1100", 0),
    ("Кабель", "Аксесуари", "95", 8),
)


def sample_products() -> list[Product]:
    return [Product(n, c, Decimal(p), q) for n, c, p, q in SAMPLE]
