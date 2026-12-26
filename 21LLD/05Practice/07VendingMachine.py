"""
Vending Machine is a machine with multiple products displayed, user can select an product. Machine will have product to slot mapping, product has a cost that user will have to pay to get the product dispense from the slot.

Primary Requirement:
- Above

Error:
- If product count == 0, raise error while selecting
- Handle transaction failure
- Handle insufficient balance

Scope:
- Thread safe dispense one by one
- Different payment methods
- Different product types

class design:

VendingMachine:
- VendingMachineState
- Inventory
- display_products()
- set_state()

DisplayProductState
ProductSelectedState
TransactionInProgressState
DispensingState

Inventory
- slots
- Register_slot(slotId, productId)
- add_product(slotId, count)
- dispense(slotId)

Slot
- Id
- ProductId
- Capacity
- Count

Product
- id
- name
- pricez

TransactionStrategy
- process

UPITransactionStrategy
VendikenTokenStrategy

"""

import threading
from abc import ABC, abstractmethod


class InsufficientBalanceError(Exception):
    pass


class OutOfStockError(Exception):
    pass


class InvalidSlotError(Exception):
    pass


class TransactionFailedError(Exception):
    pass


class Product:
    def __init__(self, product_id: str, name: str, price: float):
        self.product_id = product_id
        self.name = name
        self.price = price


class Slot:
    def __init__(self, slot_id: str, capacity: int):
        self.slot_id = slot_id
        self.capacity = capacity
        self.product = None
        self.count = 0

    def add_product(self, product: Product, count: int):
        if count < 0:
            raise ValueError("Count cannot be negative")

        if self.product is not None and self.product.product_id != product.product_id:
            raise ValueError("Slot contains a different product")

        if self.count + count > self.capacity:
            raise ValueError("Slot capacity exceeded")

        self.product = product
        self.count += count

    def remove_one(self):
        if self.count == 0:
            raise OutOfStockError(f"Slot {self.slot_id} is out of stock")

        self.count -= 1


class Inventory:
    def __init__(self):
        self.slots = {}

    def register_slot(self, slot_id: str, capacity: int):
        if slot_id in self.slots:
            raise ValueError("Slot is already registered")

        self.slots[slot_id] = Slot(slot_id, capacity)

    def add_product(self, slot_id: str, product: Product, count: int):
        if slot_id not in self.slots:
            raise InvalidSlotError(f"Unknown slot: {slot_id}")

        self.slots[slot_id].add_product(product, count)

    def get_slot(self, slot_id: str):
        if slot_id not in self.slots:
            raise InvalidSlotError(f"Unknown slot: {slot_id}")
        return self.slots[slot_id]

    def dispense(self, slot_id: str):
        slot = self.get_slot(slot_id)
        slot.remove_one()
        return slot.product


class PaymentStrategy(ABC):
    @abstractmethod
    def process(self, amount: float) -> bool:
        pass


class CashPayment(PaymentStrategy):
    def __init__(self):
        self.balance = 0.0

    def add_cash(self, amount: float):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount

    def process(self, amount: float) -> bool:
        if self.balance < amount:
            return False
        self.balance -= amount
        return True


class UPIPayment(PaymentStrategy):
    def __init__(self, success: bool = True):
        self.success = success

    def process(self, amount: float) -> bool:
        return self.success


class VendingMachineState(ABC):
    @abstractmethod
    def select_product(self, slot_id: str):
        pass

    @abstractmethod
    def insert_payment(self, payment: PaymentStrategy):
        pass

    @abstractmethod
    def dispense(self):
        pass

    @abstractmethod
    def cancel(self):
        pass


class VendingMachine:
    def __init__(self):
        self.inventory = Inventory()
        self.state = None
        self.selected_slot = None
        self.payment = None
        self.lock = threading.RLock()
        self.set_state(DisplayProductState(self))

    def set_state(self, state: "VendingMachineState"):
        self.state = state

    def register_slot(self, slot_id: str, capacity: int):
        self.inventory.register_slot(slot_id, capacity)

    def add_product(self, slot_id: str, product: Product, count: int):
        self.inventory.add_product(slot_id, product, count)

    def display_products(self):
        products = []
        for slot in self.inventory.slots.values():
            if slot.product is not None:
                products.append((slot.slot_id, slot.product.name, slot.product.price, slot.count))
        return products

    def select_product(self, slot_id: str):
        self.state.select_product(slot_id)

    def insert_payment(self, payment: PaymentStrategy):
        self.state.insert_payment(payment)

    def dispense(self):
        self.state.dispense()

    def cancel(self):
        self.state.cancel()


class DisplayProductState(VendingMachineState):
    def __init__(self, machine: VendingMachine):
        self.machine = machine

    def select_product(self, slot_id: str):
        slot = self.machine.inventory.get_slot(slot_id)

        if slot.count == 0:
            raise OutOfStockError(f"Slot {slot_id} is out of stock")

        if slot.product is None:
            raise InvalidSlotError(f"Slot {slot_id} has no product")

        self.machine.selected_slot = slot_id
        self.machine.set_state(ProductSelectedState(self.machine))

    def insert_payment(self, payment: PaymentStrategy):
        raise RuntimeError("Select a product first")

    def dispense(self):
        raise RuntimeError("Select a product and payment first")

    def cancel(self):
        self.machine.selected_slot = None
        self.machine.payment = None


class ProductSelectedState(VendingMachineState):
    def __init__(self, machine: VendingMachine):
        self.machine = machine

    def select_product(self, slot_id: str):
        raise RuntimeError("A product is already selected")

    def insert_payment(self, payment: PaymentStrategy):
        self.machine.payment = payment
        self.machine.set_state(TransactionInProgressState(self.machine))

    def dispense(self):
        raise RuntimeError("Payment is required before dispensing")

    def cancel(self):
        self.machine.selected_slot = None
        self.machine.payment = None
        self.machine.set_state(DisplayProductState(self.machine))


class TransactionInProgressState(VendingMachineState):
    def __init__(self, machine: VendingMachine):
        self.machine = machine

    def select_product(self, slot_id: str):
        raise RuntimeError("Transaction is already in progress")

    def insert_payment(self, payment: PaymentStrategy):
        raise RuntimeError("Payment has already been inserted")

    def dispense(self):
        machine = self.machine

        with machine.lock:
            slot = machine.inventory.get_slot(machine.selected_slot)

            if slot.count == 0:
                machine.selected_slot = None
                machine.payment = None
                machine.set_state(DisplayProductState(machine))
                raise OutOfStockError("Product became out of stock")

            if not machine.payment.process(slot.product.price):
                machine.payment = None
                machine.selected_slot = None
                machine.set_state(DisplayProductState(machine))
                raise InsufficientBalanceError("Payment failed or insufficient balance")

            try:
                product = machine.inventory.dispense(machine.selected_slot)
            except Exception as error:
                machine.payment = None
                machine.selected_slot = None
                machine.set_state(DisplayProductState(machine))
                raise TransactionFailedError("Failed to dispense product") from error

        machine.selected_slot = None
        machine.payment = None
        machine.set_state(DispensingState(machine, product))
        print(f"Dispensed: {product.name}")
        machine.set_state(DisplayProductState(machine))

    def cancel(self):
        self.machine.selected_slot = None
        self.machine.payment = None
        self.machine.set_state(DisplayProductState(self.machine))


class DispensingState(VendingMachineState):
    def __init__(self, machine: VendingMachine, product: Product):
        self.machine = machine
        self.product = product

    def select_product(self, slot_id: str):
        raise RuntimeError("Wait until dispensing is complete")

    def insert_payment(self, payment: PaymentStrategy):
        raise RuntimeError("Wait until dispensing is complete")

    def dispense(self):
        raise RuntimeError("Product is already being dispensed")

    def cancel(self):
        raise RuntimeError("Cannot cancel during dispensing")


if __name__ == "__main__":
    machine = VendingMachine()
    machine.register_slot("A1", 5)

    cola = Product("P1", "Cola", 25)
    machine.add_product("A1", cola, 2)

    print(machine.display_products())

    machine.select_product("A1")
    cash = CashPayment()
    cash.add_cash(30)
    machine.insert_payment(cash)
    machine.dispense()

    print(machine.display_products())