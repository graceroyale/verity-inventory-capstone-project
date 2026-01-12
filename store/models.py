# This module defines the product models for the inventory system

from __future__ import annotations

from abc import ABC, abstractmethod


# Helper function to format amounts in Nigerian Naira
def format_naira(amount: float) -> str:
    return f"₦{amount:,.2f}"


# Abstract Base Class enforcing a common product structure
class Product(ABC):
    # Okay so... every product must have a name and a price
    def __init__(self, name: str, price: float) -> None:
        self._name = name        # protected attribute as required
        self._price = float(price)

    # Every child class must implement this method
    @abstractmethod
    def get_total_price(self, quantity: int) -> float:
        pass

    # Concrete method shared by all products
    def display_info(self) -> None:
        print(f"Product: {self._name} | Base Price: {format_naira(self._price)}")


# Physical products incur shipping and have weight
class PhysicalProduct(Product):
    SHIPPING_FEE_PER_KG = 5.0  # treated as ₦5 per kg

    def __init__(self, name: str, price: float, weight: float) -> None:
        super().__init__(name, price)
        self.weight = float(weight)

    # Total price includes shipping cost
    def get_total_price(self, quantity: int) -> float:
        base_cost = self._price * quantity
        shipping_cost = self.weight * self.SHIPPING_FEE_PER_KG * quantity
        return base_cost + shipping_cost


# Digital products have no shipping cost
class DigitalProduct(Product):
    def __init__(self, name: str, price: float, download_link: str) -> None:
        super().__init__(name, price)
        self.download_link = download_link

    # Digital products only depend on price and quantity
    def get_total_price(self, quantity: int) -> float:
        return self._price * quantity
