# Coffee Shop Domain Model

This project implements a simple domain model for a coffee shop using Python OOP principles. It models the relationships between **Customers**, **Coffees**, and **Orders**, while enforcing validation and business rules.

## Features

### ✔ Customer
- Has a valid name (1–15 characters)
- Can create new orders
- Can view their orders
- Can list unique coffees they have ordered
- Class method `most_aficionado(coffee)` returns the customer who spent the most on a specific coffee

### ✔ Coffee
- Has a valid name (min 3 characters)
- Can list all orders for that coffee
- Can list unique customers who ordered it
- Computes:
  - Number of orders
  - Average price of its orders

### ✔ Order
- Connects a `Customer` and a `Coffee`
- Requires:
  - `customer` → Customer instance
  - `coffee` → Coffee instance
  - `price`   → float between 1.0 and 10.0

## Project Structure

```
coffee_shop/
│
├── customer.py
├── coffee.py
├── order.py
├── debug.py
└── README.md
```

## Testing

This project supports `pytest`:

```bash
pytest
```

## Requirements

- Python 3.8+
- pipenv (recommended)

---

A simple, clean OOP exercise designed to practice object relationships, validation, and class methods.
