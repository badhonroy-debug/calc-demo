"""Unit conversions."""

KM_PER_MILE = 1.609344


def celsius_to_fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    return fahrenheit - 32 * 5 / 9


def km_to_miles(km: float) -> float:
    return km * KM_PER_MILE
