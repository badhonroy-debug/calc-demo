"""calc: a tiny calculator library."""

from calc.convert import celsius_to_fahrenheit, fahrenheit_to_celsius, km_to_miles
from calc.descriptive import median
from calc.money import split_bill
from calc.ops import add, divide, multiply, percent, subtract
from calc.parse import parse_number
from calc.stats import average, maximum

__all__ = [
    "add", "subtract", "multiply", "divide", "percent",
    "average", "maximum", "median",
    "celsius_to_fahrenheit", "fahrenheit_to_celsius", "km_to_miles",
    "split_bill", "parse_number",
]
