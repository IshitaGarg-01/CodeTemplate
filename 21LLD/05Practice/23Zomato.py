"""
Zomato / Food Ordering
======================

Primary Requirements:
- Users can browse restaurants and menu items.
- Users can add items to a cart.
- An order is created from a restaurant and cart.
- The order tracks pending, confirmed, delivered, or cancelled status.

Entities:
- User
- Restaurant
- MenuItem
- Cart
- Order
- FoodOrderingService
"""

from enum import Enum
from datetime import datetime
import uuid


class OrderStatus(Enum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    DELIVERED = "DELIVERED"
    CANCELLED = "CANCELLED"


class User:
    def __init__(self, user_id: str, name: str):
        self.user_id = user_id
        self.name = name


class MenuItem:
    def __init__(self, item_id: str, name: str, price: float):
        self.item_id = item_id
        self.name = name
        self.price = price


class Restaurant:
    def __init__(self, restaurant_id: str, name: str):
        self.restaurant_id = restaurant_id
        self.name = name
        self.menu = {}

    def add_item(self, item: MenuItem):
        self.menu[item.item_id] = item


class Cart:
    def __init__(self, restaurant: Restaurant):
        self.restaurant = restaurant
        self.items = []

    def add_item(self, item_id: str, quantity: int = 1):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        item = self.restaurant.menu.get(item_id)
        if item is None:
            raise ValueError("Menu item not found")

        self.items.extend([item] * quantity)

    def get_total(self):
        return round(sum(item.price for item in self.items), 2)


class Order:
    def __init__(self, order_id: str, user: User, restaurant: Restaurant, items: list):
        self.order_id = order_id
        self.user = user
        self.restaurant = restaurant
        self.items = list(items)
        self.total = round(sum(item.price for item in items), 2)
        self.status = OrderStatus.PENDING
        self.created_at = datetime.now()


class FoodOrderingService:
    def __init__(self):
        self.users = {}
        self.restaurants = {}
        self.orders = {}

    def add_user(self, user: User):
        self.users[user.user_id] = user

    def add_restaurant(self, restaurant: Restaurant):
        self.restaurants[restaurant.restaurant_id] = restaurant

    def create_cart(self, restaurant_id: str):
        restaurant = self.restaurants.get(restaurant_id)
        if restaurant is None:
            raise ValueError("Restaurant not found")
        return Cart(restaurant)

    def place_order(self, user: User, cart: Cart) -> Order:
        if not cart.items:
            raise ValueError("Cart is empty")

        order = Order(str(uuid.uuid4()), user, cart.restaurant, cart.items)
        self.orders[order.order_id] = order
        return order

    def update_status(self, order_id: str, status: OrderStatus):
        order = self.orders.get(order_id)
        if order is None:
            raise ValueError("Order not found")
        order.status = status


if __name__ == "__main__":
    service = FoodOrderingService()
    user = User("U1", "Alice")
    service.add_user(user)

    restaurant = Restaurant("R1", "Pizza House")
    restaurant.add_item(MenuItem("I1", "Margherita", 250))
    restaurant.add_item(MenuItem("I2", "Garlic Bread", 120))
    service.add_restaurant(restaurant)

    cart = service.create_cart("R1")
    cart.add_item("I1", 2)
    cart.add_item("I2")

    order = service.place_order(user, cart)
    print(order.order_id, order.total, order.status.value)
