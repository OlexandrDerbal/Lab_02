"""Виведення аналітики."""

from . import processors as ops
from . import services
from .analytics import subtotals
from .models import Product


def names(items: list[Product]) -> str:
    return ", ".join(p.name for p in items) or "немає"


def summary(items: list[Product], limit: int) -> None:
    print("Категорії:", ", ".join(sorted(ops.categories(items))))
    values = subtotals(items)
    counts = ops.counts(items)
    for key, group in ops.group_items(items).items():
        print(f"{key} ({counts[key]}): {names(group)} — {values[key]:.2f} грн")
    print(f"Вартість залишків: {services.stock_value(items):.2f} грн")
    best = services.most_expensive(items)
    if best:
        print(f"Найдорожчий товар: {best.name} — {best.price:.2f} грн")
    low = ops.select(items, ops.below(limit))
    print(f"Кількість < {limit}:", names(low))
    print("За спаданням ціни:")
    for p in ops.ordered(items, key=lambda p: p.price, reverse=True):
        print(f"  {p.name:15} {p.price:8.2f} грн   {p.quantity} шт.")
