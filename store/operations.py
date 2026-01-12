# Operations module for managing orders in the store

from __future__ import annotations

from typing import Any

from store.models import Product, format_naira


# Order class uses composition to manage products
class Order:
    def __init__(self) -> None:
        self.cart: list[dict[str, Any]] = []

    # Adds a product and quantity to the cart
    def add_item(self, product: Product, quantity: int) -> None:
        if quantity <= 0:
            print("Invalid quantity. Quantity must be greater than 0. Item skipped.")
            return

        self.cart.append({"item": product, "qty": int(quantity)})

    # Processes all items in the cart using polymorphism
    def checkout(self) -> None:
        if not self.cart:
            print("Cart is empty.")
            return

        total_cost = 0.0
        print("--- VERITY Receipt ---")

        for entry in self.cart:
            product = entry["item"]
            quantity = entry["qty"]

            # Polymorphism: each product decides how its price is calculated
            line_cost = product.get_total_price(quantity)
            total_cost += line_cost

            print(f"{product._name} (x{quantity}): {format_naira(line_cost)}")

        print(f"Grand Total: {format_naira(total_cost)}")
        
