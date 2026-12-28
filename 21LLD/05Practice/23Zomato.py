"""
Zomato / Food Ordering
======================

Primary Requirements:
Support registration of new users, delivery agents and restaurants.
Support adding restaurants and menu items.
Allow customers to search for restaurants based on city, menu or location.
Allow customers to place orders containing multiple items from a selected restaurant.
Allow customers to cancel an order while the restaurant has not started preparing it (status still PENDING or CONFIRMED).
Notify restaurants of new incoming orders and allow them to update the order status.
Auto-assign delivery agents based on availability and proximity.
Notify relevant parties when the order status changes.
Maintain order history for customers.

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
from typing import List
import threading
import uuid


class OrderStatus(Enum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    PREPARING = "PREPARING"
    READY_FOR_PICKUP = "READY_FOR_PICKUP"
    OUT_FOR_DELIVERY = "OUT_FOR_DELIVERY"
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
    def __init__(self, restaurant_id: str, name: str, city: str = "", location: "Location" = None):
        self.restaurant_id = restaurant_id
        self.name = name
        self.city = city
        self.location = location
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
        self.delivery_agent = None
        self.created_at = datetime.now()


class Location:
    def __init__(self, latitude: float, longitude: float):
        self.latitude = latitude
        self.longitude = longitude

    def distance_to(self, other: "Location") -> float:
        return ((self.latitude - other.latitude) ** 2 + (self.longitude - other.longitude) ** 2) ** 0.5


class DeliveryAgent:
    def __init__(self, agent_id: str, name: str, location: Location):
        self.agent_id = agent_id
        self.name = name
        self.location = location
        self.available = True


class OrderObserver:
    def on_status_changed(self, order: "Order", old_status: OrderStatus, new_status: OrderStatus):
        pass


class FoodOrderingService:
    def __init__(self):
        self.users = {}
        self.restaurants = {}
        self.delivery_agents = {}
        self.orders = {}
        self.order_history = {}
        self.observers = []
        self.lock = threading.RLock()

    def add_observer(self, observer: OrderObserver):
        self.observers.append(observer)

    def register_user(self, user: User):
        with self.lock:
            self.users[user.user_id] = user

    def register_restaurant(self, restaurant: Restaurant):
        with self.lock:
            self.restaurants[restaurant.restaurant_id] = restaurant

    def register_delivery_agent(self, agent: DeliveryAgent):
        with self.lock:
            self.delivery_agents[agent.agent_id] = agent

    # Convenience methods retained for the existing implementation.
    def add_user(self, user: User):
        self.register_user(user)

    def add_restaurant(self, restaurant: Restaurant):
        self.register_restaurant(restaurant)

    def search_restaurants(
        self,
        city: str = None,
        menu_item: str = None,
        location: Location = None,
    ) -> List[Restaurant]:
        results = list(self.restaurants.values())

        if city:
            results = [restaurant for restaurant in results if restaurant.city.lower() == city.lower()]

        if menu_item:
            menu_item = menu_item.lower()
            results = [
                restaurant
                for restaurant in results
                if any(menu_item in item.name.lower() for item in restaurant.menu.values())
            ]

        if location:
            results = [
                restaurant
                for restaurant in results
                if restaurant.location is not None
                and restaurant.location.distance_to(location) <= 50
            ]

        return results

    def create_cart(self, restaurant_id: str):
        restaurant = self.restaurants.get(restaurant_id)
        if restaurant is None:
            raise ValueError("Restaurant not found")
        return Cart(restaurant)

    def _notify_status_change(self, order: Order, old_status: OrderStatus, new_status: OrderStatus):
        for observer in self.observers:
            observer.on_status_changed(order, old_status, new_status)

    def _assign_delivery_agent(self, order: Order):
        if order.restaurant.location is None:
            return None

        available = [agent for agent in self.delivery_agents.values() if agent.available]
        if not available:
            return None

        agent = min(
            available,
            key=lambda item: item.location.distance_to(order.restaurant.location),
        )
        agent.available = False
        order.delivery_agent = agent
        return agent

    def place_order(self, user: User, cart: Cart) -> Order:
        if not cart.items:
            raise ValueError("Cart is empty")
        if user.user_id not in self.users:
            raise ValueError("User is not registered")

        with self.lock:
            order = Order(str(uuid.uuid4()), user, cart.restaurant, cart.items)
            self.orders[order.order_id] = order
            self.order_history.setdefault(user.user_id, []).append(order)

        self._notify_status_change(order, order.status, order.status)
        return order

    def cancel_order(self, user_id: str, order_id: str):
        order = self.orders.get(order_id)
        if order is None:
            raise ValueError("Order not found")
        if order.user.user_id != user_id:
            raise ValueError("User did not place this order")
        if order.status not in (OrderStatus.PENDING, OrderStatus.CONFIRMED):
            raise ValueError("Order can no longer be cancelled")

        if order.delivery_agent is not None:
            order.delivery_agent.available = True

        self.update_status(order_id, OrderStatus.CANCELLED)
        return True

    def update_status(self, order_id: str, status: OrderStatus):
        order = self.orders.get(order_id)
        if order is None:
            raise ValueError("Order not found")

        old_status = order.status
        order.status = status

        if status == OrderStatus.READY_FOR_PICKUP:
            self._assign_delivery_agent(order)

        if status == OrderStatus.DELIVERED and order.delivery_agent is not None:
            order.delivery_agent.available = True

        self._notify_status_change(order, old_status, status)

    def get_order_history(self, user_id: str) -> List[Order]:
        return list(self.order_history.get(user_id, []))


if __name__ == "__main__":
    service = FoodOrderingService()

    class ConsoleOrderObserver(OrderObserver):
        def on_status_changed(self, order, old_status, new_status):
            print(f"Order {order.order_id}: {old_status.value} -> {new_status.value}")

    service.add_observer(ConsoleOrderObserver())

    user = User("U1", "Alice")
    service.register_user(user)

    restaurant = Restaurant("R1", "Pizza House", city="Delhi", location=Location(28.6139, 77.2090))
    restaurant.add_item(MenuItem("I1", "Margherita", 250))
    restaurant.add_item(MenuItem("I2", "Garlic Bread", 120))
    service.register_restaurant(restaurant)

    agent = DeliveryAgent("A1", "Rahul", Location(28.6140, 77.2091))
    service.register_delivery_agent(agent)

    print("Search:", [item.name for item in service.search_restaurants(city="Delhi", menu_item="Margherita")])

    cart = service.create_cart("R1")
    cart.add_item("I1", 2)
    cart.add_item("I2")

    order = service.place_order(user, cart)
    service.update_status(order.order_id, OrderStatus.CONFIRMED)
    service.update_status(order.order_id, OrderStatus.PREPARING)
    service.update_status(order.order_id, OrderStatus.READY_FOR_PICKUP)

    print("Total:", order.total)
    print("Assigned agent:", order.delivery_agent.name if order.delivery_agent else None)
    print("History count:", len(service.get_order_history("U1")))

    try:
        service.cancel_order("U1", order.order_id)
    except ValueError as error:
        print("Cancel check:", error)

    service.update_status(order.order_id, OrderStatus.OUT_FOR_DELIVERY)
    service.update_status(order.order_id, OrderStatus.DELIVERED)
