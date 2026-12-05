"""
ATM machine is a machine that allows customers to perform banking transactions without the need for a human teller.

Primary functions of an ATM machine include:
- Inserting a card
- Authenticating using a PIN
- Checking account balance
- Withdrawing cash
- Depositing
- Ejecting the card

Error handling:
- Card already inserted
- Card not inserted
- Not authenticated yet
- Incorrect PIN
- Insufficient funds

Scope:
- The ATM machine will only handle one card at a time.
- Thread safe implementation is required as multiple customers can use the ATM machine at the same time.
- Consistent transaction handling is required to ensure that the account balance is updated correctly even in the case of concurrent transactions.

As we see we have multiple states in the ATM machine, we can use the State design pattern to manage the different states of the ATM machine. Each state will have its own behavior and will handle the transitions to other states.
Otherwise we will have a very tightly coupled code with a lot of if-else statements to handle the different states and transitions.

We can use strategy pattern to handle the different operations (check balance, withdraw, deposit) as well. Each operation can be implemented as a separate strategy that can be executed based on the current state of the ATM machine.

Class Design:
ATMMachine
- current ATMState (Idle, CardInserted, Authenticated, TransactionInProgress)
- current_card
- cash_inventory
- bank_service
- insert_card(card)
- enter_pin(pin)
- set_transaction_strategy(strategy)
- process(amount[optional])
- eject_card()
- set_state(state)

ATMState (Interface)
- insert_card(card)
- enter_pin(pin)
- set_transaction_strategy(strategy)
- process(amount[optional])
- eject_card()

IdleState(ATMState)
CardInsertedState(ATMState)
AuthenticatedState(ATMState)
TransactionInProgressState(ATMState)

CashInventory
- cash_map (mapping of denomination to count)
- total_cash
- dispense_cash(amount)
- add_cash(cash_map)

TransactionStrategy (Interface)
- execute()

CheckBalanceStrategy(TransactionStrategy)
WithdrawStrategy(TransactionStrategy)
DepositStrategy(TransactionStrategy)

Card
- card_number
- cardholder_name
- expiration_date

Account:
- account_number
- balance
- account_holder_name

User
- name
- Card
- Account

BankService
- card_database (mapping of card_number to Account)
- pwd_database (mapping of card_number to pin)
- authenticate(card, pin)

"""

import heapq
from abc import ABC, abstractmethod

class ATMMachine:
    def __init__(self, bank_service):
        self.state = IdleState(self)
        self.current_card = None
        self.cash_inventory = CashInventory()
        self.bank_service = bank_service

    @classmethod
    def get_instance(cls):
        if not hasattr(cls, "_instance"):
            cls._instance = cls()
        return cls._instance

    def add_cash(self, cash_map):
        self.cash_inventory.add_cash(cash_map)

    def insert_card(self, card):
        self.state.insert_card(card)

    def enter_pin(self, pin):
        self.state.enter_pin(pin)

    def set_transaction_strategy(self, strategy):
        self.state.set_transaction_strategy(strategy)

    def process(self, amount=None):
        self.state.process(amount)

    def eject_card(self):
        self.state.eject_card()

    def set_state(self, state):
        self.state = state

    def reset(self):
        self.state.eject_card()

class ATMState(ABC):
    @abstractmethod
    def __init__(self, atm_machine):
        pass

    @abstractmethod
    def insert_card(self, card):
        pass

    @abstractmethod
    def enter_pin(self, pin):
        pass

    @abstractmethod
    def set_transaction_strategy(self, strategy):
        pass

    @abstractmethod
    def process(self, amount=None):
        pass

    @abstractmethod
    def eject_card(self):
        pass

class IdleState(ATMState):
    def __init__(self, atm_machine):
        self.atm_machine = atm_machine

    def insert_card(self, card):
        self.atm_machine.current_card = card
        self.atm_machine.set_state(CardInsertedState(self.atm_machine))

    def enter_pin(self, pin):
        raise Exception("No card inserted. Please insert a card first.")

    def set_transaction_strategy(self, strategy):
        raise Exception("No card inserted. Please insert a card first.")

    def process(self, amount=None):
        raise Exception("No card inserted. Please insert a card first.")

    def eject_card(self):
        print("No card to eject. Please insert a card first.")

class CardInsertedState(ATMState):
    def __init__(self, atm_machine):
        self.atm_machine = atm_machine

    def insert_card(self, card):
        raise Exception("Card already inserted. Please enter your PIN.")

    def enter_pin(self, pin):
        if self.atm_machine.bank_service.authenticate(self.atm_machine.current_card, pin):
            self.atm_machine.set_state(AuthenticatedState(self.atm_machine))
        else:
            raise Exception("Incorrect PIN. Please try again.")

    def set_transaction_strategy(self, strategy):
        raise Exception("Please enter your PIN first.")

    def process(self, amount=None):
        raise Exception("Please enter your PIN first.")

    def eject_card(self):
        self.atm_machine.current_card = None
        self.atm_machine.set_state(IdleState(self.atm_machine))

class AuthenticatedState(ATMState):
    def __init__(self, atm_machine):
        self.atm_machine = atm_machine

    def insert_card(self, card):
        raise Exception("Card already inserted. Please select a transaction.")

    def enter_pin(self, pin):
        raise Exception("Already authenticated. Please select a transaction.")

    def set_transaction_strategy(self, strategy):
        self.atm_machine.set_state(TransactionInProgressState(self.atm_machine))
        self.atm_machine.state.set_transaction_strategy(strategy)

    def process(self, amount=None):
        raise Exception("Please select a transaction first.")

    def eject_card(self):
        self.atm_machine.current_card = None
        self.atm_machine.set_state(IdleState(self.atm_machine))

class TransactionInProgressState(ATMState):
    def __init__(self, atm_machine):
        self.atm_machine = atm_machine
        self.transaction_strategy = None

    def insert_card(self, card):
        raise Exception("Transaction in progress. Please wait.")

    def enter_pin(self, pin):
        raise Exception("Transaction in progress. Please wait.")

    def set_transaction_strategy(self, strategy):
        self.transaction_strategy = strategy

    def process(self, amount=None):
        if self.transaction_strategy is None:
            raise Exception("No transaction selected. Please select a transaction first.")
        self.transaction_strategy.execute(self.atm_machine.current_card, amount)
        self.atm_machine.set_state(AuthenticatedState(self.atm_machine))

    def eject_card(self):
        raise Exception("Transaction in progress. Please wait.")

class CashInventory:
    def __init__(self):
        self.cash_map = [] # heap of (denomination, count) pairs

    def total_cash(self):
        return sum(denomination * count for denomination, count in self.cash_map)

    def lowest_denomination(self):
        if not self.cash_map:
            return None
        return min(denomination for denomination, _ in self.cash_map)

    def dispense_cash(self, amount):
        # Intelligently dispense minimum number of notes for the given amount
        if amount > self.total_cash():
            raise Exception("Insufficient cash in the ATM machine.")
        heap = []
        while amount > 0:
            if not self.cash_map:
                raise Exception("Insufficient cash in the ATM machine.")
            try:
                denomination, count = heapq.heappop(self.cash_map)
            except IndexError:
                print("Insufficient cash in the ATM machine.")
                break
            if denomination > amount:
                heapq.heappush(heap, (denomination, count))
                continue
            num_notes = min(count, amount // denomination)
            amount -= num_notes * denomination
            count -= num_notes
            if count > 0:
                heapq.heappush(heap, (denomination, count))

        self.cash_map = heap
        return amount

    def add_cash(self, cash_map):
        for denomination, count in cash_map.items():
            heapq.heappush(self.cash_map, (denomination, count))

class TransactionStrategy(ABC):
    @abstractmethod
    def __init__(self, atm_machine, bank_service, account):
        pass

    @abstractmethod
    def execute(self, card=None, amount=None):
        pass

class CheckBalanceStrategy(TransactionStrategy):
    def __init__(self, atm_machine, bank_service):
        self.atm_machine = atm_machine
        self.bank_service = bank_service

    def execute(self, card=None, amount=None):
        account = self.bank_service.get_account(card)
        print(f"Your current balance is: {account.balance}")
        return account.balance

class WithdrawStrategy(TransactionStrategy):
    def __init__(self, atm_machine, bank_service):
        self.atm_machine = atm_machine
        self.bank_service = bank_service

    def validate_withdrawal(self, card, amount):
        if amount is None:
            raise Exception("Please enter an amount to withdraw.")
        account = self.bank_service.get_account(card)
        if account.balance < amount:
            raise Exception("Insufficient funds in your account.")
        if self.atm_machine.cash_inventory.total_cash() < amount:
            raise Exception("Insufficient cash in the ATM machine.")
        if amount % self.atm_machine.cash_inventory.lowest_denomination() != 0:
            raise Exception("Requested amount is not a multiple of the lowest denomination available in the ATM machine.")

    def execute(self, card=None, amount=None):
        try:
            self.validate_withdrawal(card, amount)
        except Exception as ex:
            self.atm_machine.set_state(AuthenticatedState(self.atm_machine))
            raise ex
        account = self.bank_service.get_account(card)
        try:
            remaining_amount = self.atm_machine.cash_inventory.dispense_cash(amount)
        except Exception as ex:
            self.atm_machine.set_state(AuthenticatedState(self.atm_machine))
            raise ex
        account.update_balance(account.balance - (amount - remaining_amount))
        print(f"Please collect your cash. Your new balance is: {account.balance}")

class DepositStrategy(TransactionStrategy):
    def __init__(self, atm_machine, bank_service):
        self.atm_machine = atm_machine
        self.bank_service = bank_service

    def execute(self, card=None, amount=None):
        if amount is None:
            raise Exception("Please enter an amount to deposit.")
        account = self.bank_service.get_account(card)
        account.update_balance(account.balance + amount)
        print(f"Deposit successful. Your new balance is: {account.balance}")

class BankService:
    def __init__(self, card_database, pwd_database):
        self.card_database = card_database
        self.pwd_database = pwd_database

    def authenticate(self, card, pin):
        if card.card_number not in self.pwd_database:
            return False
        return self.pwd_database[card.card_number] == pin

    def get_account(self, card):
        if card.card_number not in self.card_database:
            raise Exception("Card not found in the database.")
        return self.card_database[card.card_number]

class Card:
    def __init__(self, card_number, cardholder_name, expiration_date):
        self.card_number = card_number
        self.cardholder_name = cardholder_name
        self.expiration_date = expiration_date

class Account:
    def __init__(self, account_number, balance, account_holder_name):
        self.account_number = account_number
        self.balance = balance
        self.account_holder_name = account_holder_name

class User:
    def __init__(self, name):
        self.name = name
        self.card = None
        self.account = None

    def set_card(self, card):
        self.card = card

    def set_account(self, account):
        self.account = account

def main():
    user = User("John Doe")
    card = Card("1234-5678-9012-3456", "John Doe", "12/25")
    account = Account("1234567890", 1000, "John Doe")
    user.set_card(card)
    user.set_account(account)

    curr_balance = account.balance
    print(f"Initial balance: {curr_balance}")

    # Create bank service with some dummy data
    card_database = {
        card.card_number: account
    }
    pwd_database = {
        card.card_number: "1234"
    }
    bank_service = BankService(card_database, pwd_database)

    # Create ATM machine
    atm_machine = ATMMachine(bank_service)

    atm_machine.add_cash({100: 10,
                           50:20,
                          20: 30,
                          10: 50})

    # Happy path
    try:
        atm_machine.insert_card(user.card)
        atm_machine.enter_pin("1234")
        atm_machine.set_transaction_strategy(CheckBalanceStrategy(atm_machine, bank_service))
        atm_machine.process()
        atm_machine.set_transaction_strategy(WithdrawStrategy(atm_machine, bank_service))
        atm_machine.process(200)
        atm_machine.eject_card()
    except Exception as ex:
        print(f"Error: {ex}")
        atm_machine.reset()

    after_withdraw_balance = account.balance
    if after_withdraw_balance != curr_balance - 200:
        print(f"Error: Balance not updated correctly after withdrawal. Expected: {curr_balance - 200}, Actual: {after_withdraw_balance}")
    else:
        curr_balance = after_withdraw_balance

    # Incorrect PIN
    try:
        atm_machine.insert_card(user.card)
        atm_machine.enter_pin("0000")
    except Exception as ex:
        print(f"Error: {ex}")
        atm_machine.reset()

    # Insufficient funds
    try:
        atm_machine.insert_card(user.card)
        atm_machine.enter_pin("1234")
        atm_machine.set_transaction_strategy(WithdrawStrategy(atm_machine, bank_service))
        atm_machine.process(2000)
    except Exception as ex:
        print(f"Error: {ex}")
        atm_machine.reset()

    after_withdraw_balance = account.balance
    if after_withdraw_balance != curr_balance:
        print(f"Error: Balance should not be updated after failed withdrawal. Expected: {curr_balance}, Actual: {after_withdraw_balance}")

    # Card not inserted
    try:
        atm_machine.enter_pin("1234")
    except Exception as ex:
        print(f"Error: {ex}")
        atm_machine.reset()

    # Card already inserted
    try:
        atm_machine.insert_card(user.card)
        atm_machine.insert_card(user.card)
    except Exception as ex:
        print(f"Error: {ex}")
        atm_machine.reset()

    # Transaction in progress
    try:
        atm_machine.insert_card(user.card)
        atm_machine.enter_pin("1234")
        atm_machine.set_transaction_strategy(WithdrawStrategy(atm_machine, bank_service))
        atm_machine.process(200)
        atm_machine.eject_card()
    except Exception as ex:
        print(f"Error: {ex}")
        atm_machine.reset()

    after_withdraw_balance = account.balance
    if after_withdraw_balance != curr_balance - 200:
        print(f"Error: Balance not updated correctly after withdrawal. Expected: {curr_balance - 200}, Actual: {after_withdraw_balance}")
    else:
        curr_balance = after_withdraw_balance

    # Denomination not multiple
    try:
        atm_machine.insert_card(user.card)
        atm_machine.enter_pin("1234")
        atm_machine.set_transaction_strategy(WithdrawStrategy(atm_machine, bank_service))
        atm_machine.process(55) # Assuming we don't have 5 denomination notes
    except Exception as ex:
        print(f"Error: {ex}")
        atm_machine.reset()

    after_withdraw_balance = account.balance
    if after_withdraw_balance != curr_balance:
        print(f"Error: Balance should not be updated after failed withdrawal. Expected: {curr_balance}, Actual: {after_withdraw_balance}")

if __name__ == "__main__":
    main()