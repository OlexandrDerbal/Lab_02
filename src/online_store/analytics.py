"""Статистика каталогу."""

from decimal import Decimal

from .decorators import timed
from .models import Product
from .processors import group_items
from .services import stock_value


@timed("Час розрахунку за категоріями")
def subtotals(items: list[Product]) -> dict[str, Decimal]:
    groups = group_items(items)
    return {key: stock_value(group) for key, group in groups.items()}
