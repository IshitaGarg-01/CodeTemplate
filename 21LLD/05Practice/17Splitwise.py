"""
Splitwise
=========

Primary Requirements:
- Add users and track the amount they owe or are owed.
- Add an expense with one payer and a list of users who share it.
- Support equal, exact, and percentage splits.
- Simplify balances between users by minimizing direct transfers. Support simplify debts.

Entities:
- User: user id and name.
- Expense: total amount, payer, and split details.
- Split: a user's share and optional percentage.
- SplitStrategy: validates and calculates each user's share.
- Splitwise: manages users, expenses, balances, and debt simplification.

Balance convention:
- balance[user] > 0: user should receive money.
- balance[user] < 0: user should pay money.
"""

from abc import ABC, abstractmethod
from collections import defaultdict
from typing import Dict, List


class User:
    def __init__(self, user_id: str, name: str):
        self.user_id = user_id
        self.name = name


class Split:
    def __init__(self, user: User, amount: float = 0.0, percent: float = 0.0):
        self.user = user
        self.amount = amount
        self.percent = percent


class Expense:
    def __init__(self, expense_id: str, description: str, amount: float, payer: User):
        self.expense_id = expense_id
        self.description = description
        self.amount = amount
        self.payer = payer


class SplitStrategy(ABC):
    @abstractmethod
    def calculate(self, expense: Expense, users: List[User]) -> List[Split]:
        pass


class EqualSplit(SplitStrategy):
    def calculate(self, expense: Expense, users: List[User]) -> List[Split]:
        if not users:
            raise ValueError("At least one user must be included in the split")

        share = round(expense.amount / len(users), 2)
        return [Split(user, share) for user in users]


class ExactSplit(SplitStrategy):
    def __init__(self, amounts: Dict[str, float]): # userid to amount mapping
        self.amounts = amounts

    def calculate(self, expense: Expense, users: List[User]) -> List[Split]:
        if round(sum(self.amounts.values()), 2) != round(expense.amount, 2):
            raise ValueError("Exact split amounts must equal the expense amount")

        return [
            Split(user, round(self.amounts.get(user.user_id, 0.0), 2))
            for user in users
        ]


class PercentSplit(SplitStrategy):
    def __init__(self, percentages: Dict[str, float]): # userid to percentage mapping
        self.percentages = percentages

    def calculate(self, expense: Expense, users: List[User]) -> List[Split]:
        if round(sum(self.percentages.values()), 2) != 100:
            raise ValueError("Percent split must add up to 100")

        return [
            Split(
                user,
                round(expense.amount * self.percentages.get(user.user_id, 0.0) / 100, 2),
            )
            for user in users
        ]


class Splitwise:
    def __init__(self):
        self.users = {}
        self.expenses = []
        self.balance = defaultdict(float)

    def add_user(self, user: User):
        if user.user_id in self.users:
            raise ValueError("User already exists")
        self.users[user.user_id] = user

    def add_expense(
        self,
        expense: Expense,
        users: List[User],
        strategy: SplitStrategy,
    ):
        if expense.amount <= 0:
            raise ValueError("Expense amount must be positive")

        if expense.payer.user_id not in self.users:
            raise ValueError("Payer is not registered")

        if not users:
            raise ValueError("At least one participant is required")

        calculated_splits = strategy.calculate(expense, users)

        # Payer paid the complete expense.
        self.balance[expense.payer.user_id] += expense.amount

        # Each participant owes their calculated share.
        for split in calculated_splits:
            participant_id = split.user.user_id

            if participant_id not in self.users:
                raise ValueError("Participant is not registered")

            self.balance[participant_id] -= split.amount

        self.expenses.append(expense)

    def get_balance(self, user_id: str):
        if user_id not in self.users:
            raise ValueError("User not found")
        return round(self.balance[user_id], 2)

    def print_balances(self):
        for user_id in self.users:
            print(f"{self.users[user_id].name}: {self.get_balance(user_id):.2f}")

    def simplify_debts(self):
        """Match debtors with creditors and return the minimum direct transfers."""
        debtors = []
        creditors = []

        for user_id, amount in self.balance.items():
            amount = round(amount, 2)

            if amount < 0:
                debtors.append([user_id, -amount])
            elif amount > 0:
                creditors.append([user_id, amount])

        transfers = []
        debtor_index = 0
        creditor_index = 0

        while debtor_index < len(debtors) and creditor_index < len(creditors):
            debtor_id, debt = debtors[debtor_index]
            creditor_id, credit = creditors[creditor_index]

            amount = round(min(debt, credit), 2)
            debtor_name = self.users[debtor_id].name
            creditor_name = self.users[creditor_id].name
            transfers.append((debtor_name, creditor_name, amount))

            debt -= amount
            credit -= amount

            if debt == 0:
                debtor_index += 1
            if credit == 0:
                creditor_index += 1

            debtors[debtor_index - 1 if debt == 0 else debtor_index][1] = debt
            creditors[creditor_index - 1 if credit == 0 else creditor_index][1] = credit

        return transfers


if __name__ == "__main__":
    splitwise = Splitwise()

    alice = User("u1", "Alice")
    bob = User("u2", "Bob")
    charlie = User("u3", "Charlie")

    splitwise.add_user(alice)
    splitwise.add_user(bob)
    splitwise.add_user(charlie)

    dinner = Expense("e1", "Dinner", 300, alice)
    splitwise.add_expense(
        dinner,
        [alice, bob, charlie],
        EqualSplit(),
    )

    splitwise.print_balances()

    exact_expense = Expense("e2", "Taxi", 300, bob)
    splitwise.add_expense(
        exact_expense,
        [alice, bob, charlie],
        ExactSplit({"u1": 120, "u2": 100, "u3": 80}),
    )

    percent_expense = Expense("e3", "Hotel", 1000, charlie)
    splitwise.add_expense(
        percent_expense,
        [alice, bob, charlie],
        PercentSplit({"u1": 50, "u2": 30, "u3": 20}),
    )

    print("\nFinal balances:")
    splitwise.print_balances()

    print("Simplified debts:")
    for debtor, creditor, amount in splitwise.simplify_debts():
        print(f"{debtor} pays {creditor}: {amount:.2f}")
