# VERITY – Smart Inventory Management System

This project is my capstone assignment for the Data Epic Beginners without experience cohort.

VERITY is a simple backend inventory system that supports both **physical** and **digital** products.  
The goal of the project is to demonstrate core Object-Oriented Programming (OOP) concepts in Python in a clear and beginner-friendly way.

So, the focus here is not on building a full application, but on showing that I understand *how* and *why* these concepts work.

---

## Project Objectives

This project demonstrates the following required concepts:

- **Abstraction** using an Abstract Base Class (ABC)
- **Inheritance** through specialized product types
- **Polymorphism** by treating all products uniformly during checkout
- **Encapsulation** using protected attributes
- **Modularization** through a clean package structure

---

## Project Structure

inventory_project/
├── main.py
└── store/
├── init.py
├── models.py
└── operations.py

- `main.py`  
  Entry point that runs the application.

- `store/models.py`  
  Contains the `Product` abstract base class and its child classes:
  - `PhysicalProduct`
  - `DigitalProduct`

- `store/operations.py`  
  Contains the `Order` class, which handles cart operations and checkout logic.

## How the System Works

### Products
- All products inherit from a common `Product` base class.
- Each product must implement `get_total_price(quantity)`.

### Physical Products
- Have weight.
- Incur shipping costs.
- Total cost includes base price and shipping.

### Digital Products
- Have no shipping cost.
- Total cost depends only on price and quantity.

### Orders
- The `Order` class stores products in a cart.
- During checkout, it does not check product types.
- Each product calculates its own total price.
- This is where **polymorphism** is applied.

## Running the Project

1. Ensure Python is installed.
2. Navigate into the project folder.
3. Run:

python main.py
You should see a receipt printed to the terminal, showing item totals and a grand total formatted in Nigerian Naira (₦).

Author
Built by Olubukola Abraham
Data Epic Capstone Project – VERITY
