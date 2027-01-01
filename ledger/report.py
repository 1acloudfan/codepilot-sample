from csv import DictReader
from decimal import Decimal


def totals(stream):
    """Group CSV expenses by category, preserving exact decimal values."""
    result = {}
    for row in DictReader(stream):
        category = row["category"].strip()
        result[category] = result.get(category, Decimal("0")) + Decimal(row["amount"])
    return result
