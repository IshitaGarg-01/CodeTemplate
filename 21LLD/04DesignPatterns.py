
from abc import ABC, abstractmethod
from enum import Enum
from re import A
from typing import Optional

"""
Creational Patterns:
"""

"""Factory Pattern"""
# when caller should not care which concrete class is used to create an object.
class PaymentMethod:
    @abstractmethod
    def process(self, amount: float):
        pass

class CreditCardPaymentMethod(PaymentMethod):
    def process(self, amount: float):
        print(f"Processing credit card payment of {amount}")
        return True

class UPIPaymentMethod(PaymentMethod):
    def process(self, amount: float):
        print(f"Processing UPI payment of {amount}")
        return True

class PaymentMethodFactory:
    def create(self, payment_method: str):
        if payment_method == "credit_card":
            return CreditCardPaymentMethod()
        elif payment_method == "upi":
            return UPIPaymentMethod()
        else:
            raise ValueError(f"Invalid payment method: {payment_method}")

CCpayment = PaymentMethodFactory().create("credit_card")
CCpayment.process(100)


"""Builder Pattern""" # Not common in python.
# when object have many optional parameters, and messy constructor.
class Pizza:
    def __init__(self):
        self._size: Optional[int] = None
        self._cheese: Optional[bool] = None
        self._toppings: Optional[list[str]] = None

    class PizzaBuilder:
        def __init__(self):
            self._pizza = Pizza()

        def set_size(self, size: int):
            self._pizza._size = size
            return self

        def set_cheese(self, cheese: bool):
            self._pizza._cheese = cheese
            return self

        def set_toppings(self, toppings: list[str]):
            self._pizza._toppings = toppings
            return self

        def build(self):
            return self._pizza

    def get_pizza(self):
        print(f"Pizza size: {self._size}, Cheese: {self._cheese}, Toppings: {self._toppings}")

housefullPizza = (Pizza().PizzaBuilder()
    .set_size(10)
    .set_cheese(True)
    .set_toppings(["mushroom", "onion"])
    .build())

margheritaPizza = (Pizza().PizzaBuilder()
    .set_size(10)
    .set_cheese(True)
    .build())

housefullPizza.get_pizza()
margheritaPizza.get_pizza()


"""Singleton Pattern"""
# when we need to ensure that only one instance of a class is created.
class DatabaseConnection:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

database_connection = DatabaseConnection()
print(database_connection)


"""
Structural Patterns:
"""

"""Decorator Pattern"""
# when we need to add optional features to an object dynamically.
class Data:
    @abstractmethod
    def save(self):
        pass

    @abstractmethod
    def load(self):
        pass

class FileData(Data):
    def __init__(self, name: str):
        self.filename = name

    def save(self, data: str):
        return f"saved({data})"

    def load(self):
        # read logic
        return "File data"

class EncryptedData(Data):
    def __init__(self, file: FileData):
        self.file = file

    def save(self, data: str):
        data = self.encrypt(data)
        return self.file.save(data)

    def load(self):
        data = self.file.load()
        return self.decrypt(data)

    def encrypt(self, data: str):
        return f"encrypted({data})"

    def decrypt(self, data: str):
        return f"decrypted({data})"

class CompressedData(Data):
    def __init__(self, file: FileData):
        self.file = file

    def save(self, data: str):
        data = self.compress(data)
        return self.file.save(data)

    def load(self):
        data = self.file.load()
        return self.decompress(data)

    def compress(self, data: str):
        return f"compressed({data})"

    def decompress(self, data: str):
        return f"decompressed({data})"

file = FileData("hello.txt")
encryptedData = EncryptedData(file)
compressedData = CompressedData(encryptedData)
print(compressedData.save("hello"))
print(compressedData.load())

"""Facade Pattern"""
# when we want to hide complex logic behind a simple interface.
class Player:
    def __init__(self, name: str, mark: str):
        self._name = name
        self._mark = mark

    def get_name(self):
        return self._name

    def get_mark(self):
        return self._mark

class Board:
    def __init__(self):
        self._size = 3
        self._board = [[0 for _ in range(self._size)] for _ in range(self._size)]

    def place_mark(self, row: int, col: int, mark: str):
        self._board[row][col] = mark

    def isvalid(self, row: int, col: int, mark: str):
        if row < 0 or row >= self._size or col < 0 or col >= self._size:
            return False
        return self._board[row][col] == 0

    def check_win(self, row: int, col: int, mark: str):
        dir = [
            [[0,1], [0,-1]],
            [[1,0], [-1,0]],
            [[1,1], [-1,-1]],
            [[1,-1], [-1,1]],
        ]


        for way in dir:
            count = 1
            for d in way:
                x = row + d[0]
                y = col + d[1]

                if (x < 0 or x >= self._size or y < 0 or y >= self._size):
                    break
                if self._board[x][y] != mark:
                    break
                count += 1
            if count == self._size:
                return True
        return False

    def is_full(self):
        return all(all(cell != 0 for cell in row) for row in self._board)

class GateState(Enum):
    PLAYING = "playing"
    WON = "won"
    DRAW = "draw"

class Game:
    def __init__(self):
        self._player1 = Player("Player 1", "X")
        self._player2 = Player("Player 2", "O")
        self._board = Board()
        self._current_player = self._player1
        self._state = GateState.PLAYING
        self._winner = None

    def makemove(self, row: int, col: int):
        if self._state != GateState.PLAYING:
            return False

        if not self._board.isvalid(row, col, self._current_player.get_mark()):
            return False

        self._board.place_mark(row, col, self._current_player.get_mark())

        if self._board.check_win(row, col, self._current_player.get_mark()):
            self._state = GateState.WON
            self._winner = self._current_player
        elif self._board.is_full():
            self._state = GateState.DRAW
        else:
            self._current_player = self._player2 if self._current_player == self._player1 else self._player1

        return True

    def get_winner(self):
        return self._winner

    def get_state(self):
        return self._state

game = Game()
game.makemove(0,0)
game.makemove(0,1)
game.makemove(0,2)
game.makemove(1,0)
game.makemove(1,1)
game.makemove(1,2)
game.makemove(2,0)
game.makemove(2,1)
game.makemove(2,2)
print(game.get_state())
print(game.get_winner())


"""
Behavioral Patterns:
"""

"""Strategy Pattern"""
# when we need to select the algorithm at runtime.
class PaymentStrategy(ABC):
    @abstractmethod
    def process(self, amount: float):
        pass

class CreditCardPaymentStrategy(PaymentStrategy):
    def process(self, amount: float):
        print(f"Processing credit card payment of {amount}")
        return True

class UPIPaymentStrategy(PaymentStrategy):
    def process(self, amount: float):
        print(f"Processing UPI payment of {amount}")
        return True

class PaymentProcessor:
    def __init__(self):
        self.payment_strategy = None

    def set_payment_strategy(self, payment_strategy: PaymentStrategy):
        self.payment_strategy = payment_strategy

    def process_payment(self, amount: float):
        if self.payment_strategy is None:
            return False
        self.payment_strategy.process(amount)

payment_processor = PaymentProcessor()
payment_processor.set_payment_strategy(UPIPaymentStrategy())
payment_processor.process_payment(100)


"""Observer Pattern"""
# when we need to notify multiple objects about a change.
class Observer(ABC):
    @abstractmethod
    def update(self, message: str):
        pass

class Scheduler(Observer):
    def update(self, message: str):
        print(f"Scheduler received message: {message}")
        return True

class Host:
    def __init__(self):
        self._observers = []

    def register_watch(self, observer: Observer):
        self._observers.append(observer)

    def unregister_watch(self, observer: Observer):
        self._observers.remove(observer)

    def connect(self):
        print("Connected to the host")
        self.notify("Connected to the host")

    def notify(self, message: str):
        for observer in self._observers:
            observer.update(message)

host = Host()
scheduler = Scheduler()
host.register_watch(scheduler)
host.connect()



"""State Pattern"""
# when we need to change the behaviour of an object based on its state.
class ATMStateMachine(ABC):
    @abstractmethod
    def insert_card(self, atm: "ATMMachine"):
        pass

    @abstractmethod
    def enter_pin(self, atm: "ATMMachine", pin: int):
        pass

    @abstractmethod
    def withdraw(self, atm: "ATMMachine", amount: int):
        pass

class IdleState(ATMStateMachine):
    def insert_card(self, atm: "ATMMachine"):
        print("Card inserted")
        atm.set_state(EnterPinState())
        return True

    def enter_pin(self, atm: "ATMMachine", pin: int):
        print("Please insert card first")
        return False

    def withdraw(self, atm: "ATMMachine", amount: int):
        print("Please insert card first")
        return False

class EnterPinState(ATMStateMachine):
    def insert_card(self, atm: "ATMMachine"):
        print("Card already inserted")
        return False

    def enter_pin(self, atm: "ATMMachine", pin: int):
        print("Pin entered")
        atm.set_state(WithdrawState())
        return True

    def withdraw(self, atm: "ATMMachine", amount: int):
        print("Please enter pin first")
        return False

class WithdrawState(ATMStateMachine):
    def insert_card(self, atm: "ATMMachine"):
        print("Card already inserted")
        return False

    def enter_pin(self, atm: "ATMMachine", pin: int):
        print("Please enter pin first")
        return False

    def withdraw(self, atm: "ATMMachine", amount: int):
        print(f"Withdraw amount {amount}")
        atm.set_state(IdleState())
        return True

class ATMMachine:
    def __init__(self):
        self._state : ATMStateMachine = IdleState()

    def set_state(self, state: ATMStateMachine):
        self._state = state

    def insert_card(self):
        return self._state.insert_card(self)

    def enter_pin(self, pin: int):
        return self._state.enter_pin(self, pin)

    def withdraw(self, amount: int):
        return self._state.withdraw(self, amount)

atm = ATMMachine()
atm.insert_card()
atm.enter_pin(1234)
atm.withdraw(100)

"""

Creational Patterns:
    - Factory Pattern
    - Builder Pattern
    - Singleton Pattern

Structural Patterns:
    - Decorator Pattern
    - Facade Pattern

Behavioral Patterns:
    - Strategy Pattern
    - Observer Pattern
    - State Pattern

"""