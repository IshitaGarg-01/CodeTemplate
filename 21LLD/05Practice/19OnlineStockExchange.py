"""
Online Stock Exchange
=====================

Primary Requirements:
- Users can place BUY and SELL orders for stocks.
- The system supports MARKET and LIMIT orders.
- Orders are matched using price and time priority.
- Successful matches create trades.
- A matched order is filled partially or completely.

Entities:
- User: owns an account and can place orders.
- Stock: stock symbol and name.
- Order: symbol, side, type, quantity, price, and status.
- Trade: buyer, seller, stock, quantity, and execution price.
- OrderBook: maintains BUY and SELL orders for one stock.
- StockExchange: manages stocks, users, and order books.
"""

from enum import Enum
from threading import RLock
from uuid import uuid4


class OrderSide(Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderType(Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"


class OrderStatus(Enum):
    OPEN = "OPEN"
    PARTIALLY_FILLED = "PARTIALLY_FILLED"
    FILLED = "FILLED"
    CANCELLED = "CANCELLED"


class User:
    def __init__(self, user_id: str, name: str):
        self.user_id = user_id
        self.name = name


class Stock:
    def __init__(self, symbol: str, name: str):
        self.symbol = symbol.upper()
        self.name = name


class Order:
    def __init__(
        self,
        user: User,
        stock: Stock,
        side: OrderSide,
        quantity: int,
        order_type: OrderType = OrderType.LIMIT,
        price: float = 0.0,
    ):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if order_type == OrderType.LIMIT and price <= 0:
            raise ValueError("Limit order requires a positive price")

        self.order_id = str(uuid4())
        self.user = user
        self.stock = stock
        self.side = side
        self.order_type = order_type
        self.quantity = quantity
        self.remaining_quantity = quantity
        self.price = price
        self.status = OrderStatus.OPEN


class Trade:
    def __init__(
        self,
        buy_order: Order,
        sell_order: Order,
        quantity: int,
        price: float,
    ):
        self.trade_id = str(uuid4())
        self.buy_order = buy_order
        self.sell_order = sell_order
        self.quantity = quantity
        self.price = price

    def __repr__(self):
        return (
            f"Trade({self.buy_order.user.name}, {self.sell_order.user.name}, "
            f"{self.buy_order.stock.symbol}, qty={self.quantity}, price={self.price})"
        )


class OrderBook:
    def __init__(self, stock: Stock):
        self.stock = stock

        # BUY: highest price first
        self.buy_orders = []

        # SELL: lowest price first
        self.sell_orders = []

        self.trades = []
        self.lock = RLock()

    def add_order(self, order: Order):
        with self.lock:
            if order.side == OrderSide.BUY:
                self.buy_orders.append(order)
                self.buy_orders.sort(
                    key=lambda item: (
                        item.order_type == OrderType.MARKET,
                        -item.price if item.order_type == OrderType.LIMIT else 0,
                        item.order_id,
                    )
                )
            else:
                self.sell_orders.append(order)
                self.sell_orders.sort(
                    key=lambda item: (
                        item.order_type == OrderType.MARKET,
                        item.price if item.order_type == OrderType.LIMIT else 0,
                        item.order_id,
                    )
                )

            return self.match()

    def _can_match(self, buy_order: Order, sell_order: Order):
        if buy_order.remaining_quantity <= 0 or sell_order.remaining_quantity <= 0:
            return False

        if buy_order.order_type == OrderType.MARKET:
            return True

        if sell_order.order_type == OrderType.MARKET:
            return True

        return buy_order.price >= sell_order.price

    def _execution_price(self, buy_order: Order, sell_order: Order):
        # Limit-price priority: use the resting/seller/buyer price after matching.
        if buy_order.order_type == OrderType.MARKET:
            return sell_order.price if sell_order.order_type == OrderType.LIMIT else 0

        if sell_order.order_type == OrderType.MARKET:
            return buy_order.price

        return min(buy_order.price, sell_order.price)

    def match(self):
        matched_trades = []

        with self.lock:
            while self.buy_orders and self.sell_orders:
                buy_order = self.buy_orders[0]
                sell_order = self.sell_orders[0]

                if not self._can_match(buy_order, sell_order):
                    break

                quantity = min(
                    buy_order.remaining_quantity,
                    sell_order.remaining_quantity,
                )
                price = self._execution_price(buy_order, sell_order)

                if price <= 0:
                    break

                trade = Trade(buy_order, sell_order, quantity, price)
                matched_trades.append(trade)
                self.trades.append(trade)

                buy_order.remaining_quantity -= quantity
                sell_order.remaining_quantity -= quantity

                if buy_order.remaining_quantity == 0:
                    buy_order.status = OrderStatus.FILLED
                    self.buy_orders.pop(0)
                else:
                    buy_order.status = OrderStatus.PARTIALLY_FILLED

                if sell_order.remaining_quantity == 0:
                    sell_order.status = OrderStatus.FILLED
                    self.sell_orders.pop(0)
                else:
                    sell_order.status = OrderStatus.PARTIALLY_FILLED

        return matched_trades

    def cancel_order(self, order: Order):
        with self.lock:
            if order.status == OrderStatus.FILLED:
                return False

            if order in self.buy_orders:
                self.buy_orders.remove(order)
            elif order in self.sell_orders:
                self.sell_orders.remove(order)
            else:
                return False

            order.status = OrderStatus.CANCELLED
            return True


class StockExchange:
    def __init__(self):
        self.users = {}
        self.stocks = {}
        self.order_books = {}

    def add_user(self, user: User):
        if user.user_id in self.users:
            raise ValueError("User already exists")
        self.users[user.user_id] = user

    def add_stock(self, stock: Stock):
        if stock.symbol in self.stocks:
            raise ValueError("Stock already exists")
        self.stocks[stock.symbol] = stock
        self.order_books[stock.symbol] = OrderBook(stock)

    def place_order(
        self,
        user: User,
        symbol: str,
        side: OrderSide,
        quantity: int,
        order_type: OrderType = OrderType.LIMIT,
        price: float = 0.0,
    ):
        symbol = symbol.upper()

        if user.user_id not in self.users:
            raise ValueError("User is not registered")

        if symbol not in self.stocks:
            raise ValueError("Unknown stock symbol")

        order = Order(
            user=user,
            stock=self.stocks[symbol],
            side=side,
            quantity=quantity,
            order_type=order_type,
            price=price,
        )

        return self.order_books[symbol].add_order(order)


if __name__ == "__main__":
    exchange = StockExchange()

    alice = User("u1", "Alice")
    bob = User("u2", "Bob")
    exchange.add_user(alice)
    exchange.add_user(bob)

    apple = Stock("AAPL", "Apple")
    exchange.add_stock(apple)

    sell = exchange.place_order(
        alice,
        "AAPL",
        OrderSide.SELL,
        quantity=10,
        order_type=OrderType.LIMIT,
        price=150,
    )

    trades = exchange.place_order(
        bob,
        "AAPL",
        OrderSide.BUY,
        quantity=6,
        order_type=OrderType.LIMIT,
        price=155,
    )

    for trade in trades:
        print(trade)
