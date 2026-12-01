from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    name: str
    price: float


BACKPACK = Product("Sauce Labs Backpack", 29.99)
BIKE_LIGHT = Product("Sauce Labs Bike Light", 9.99)
BOLT_TSHIRT = Product("Sauce Labs Bolt T-Shirt", 15.99)
FLEECE_JACKET = Product("Sauce Labs Fleece Jacket", 49.99)
ONESIE = Product("Sauce Labs Onesie", 7.99)
RED_TSHIRT = Product("Test.allTheThings() T-Shirt (Red)", 15.99)

TAX_RATE = 0.08
