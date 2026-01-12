# This is the main Python file for the inventory management system

from store.models import PhysicalProduct, DigitalProduct
from store.operations import Order


def run_store() -> None:
    # Setup demo products for VERITY
    outliers = PhysicalProduct("Outliers by Malcolm Gladwell", 12000, 2)
    genetics_ebook = DigitalProduct(
        "Genetics for the Real World (E-book)",
        8500,
        "https://verity.ng/download/genetics",
    )

    # Create order and process checkout
    my_order = Order()
    my_order.add_item(outliers, 1)
    my_order.add_item(genetics_ebook, 2)
    my_order.checkout()


if __name__ == "__main__":
    run_store()