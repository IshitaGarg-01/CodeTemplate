"""
Payment Gateway
===============

Primary Requirements:
- Process payments using different payment methods.
- Track the status of each payment transaction.
- Support UPI, Card, and Net Banking payments.
- Handle successful and failed payments.
- Support a single retry for a failed payment.

Entities:
- PaymentMethod: Strategy interface for processing a payment.
- UPIPayment, CardPayment, NetBankingPayment: concrete payment methods.
- Transaction: stores amount, payment method, status, and transaction id.
- PaymentGateway: validates and processes transactions.
- BankGateway: external/mock processor that determines success or failure.

Simple flow:
1. Create a transaction.
2. Select a payment method.
3. PaymentGateway processes the transaction.
4. The result changes the transaction status to SUCCESS or FAILED.

User / Checkout Page
        |
        | select UPI, Card, or Net Banking
        v
PaymentMethod
        |
        | process(transaction)
        v
PaymentService
        |
        | choose matching provider
        v
UPIProvider / CardProvider / NetBankingProvider
        |
        | charge(amount)
        v
BankGateway
        |
        | external bank/provider response
        v
Transaction status: SUCCESS or FAILED
        |
        | optional retry
        v
PaymentService.retry()
"""

from abc import ABC, abstractmethod
from enum import Enum
import uuid


class TransactionStatus(Enum):
    PENDING = "PENDING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"


class Transaction:
    def __init__(self, amount: float):
        if amount <= 0:
            raise ValueError("Transaction amount must be positive")

        self.transaction_id = str(uuid.uuid4())
        self.amount = amount
        self.status = TransactionStatus.PENDING


class BankGateway:
    """Mock external bank/payment processor."""

    def __init__(self, force_success: bool = True):
        self.force_success = force_success

    def process(self, method_name: str, amount: float) -> bool:
        if amount <= 0:
            return False
        return self.force_success


class PaymentProvider(ABC):
    @abstractmethod
    def charge(self, amount: float) -> bool:
        pass


class UPIProvider(PaymentProvider):
    def __init__(self, upi_id: str, bank_gateway: BankGateway):
        self.upi_id = upi_id
        self.bank_gateway = bank_gateway

    def charge(self, amount: float) -> bool:
        if "@" not in self.upi_id:
            return False
        return self.bank_gateway.process("UPI", amount)


class CardProvider(PaymentProvider):
    def __init__(self, card_number: str, bank_gateway: BankGateway):
        self.card_number = card_number
        self.bank_gateway = bank_gateway

    def charge(self, amount: float) -> bool:
        if len(self.card_number) < 12:
            return False
        return self.bank_gateway.process("CARD", amount)


class NetBankingProvider(PaymentProvider):
    def __init__(self, bank_name: str, bank_gateway: BankGateway):
        self.bank_name = bank_name
        self.bank_gateway = bank_gateway

    def charge(self, amount: float) -> bool:
        if not self.bank_name:
            return False
        return self.bank_gateway.process("NET_BANKING", amount)


class PaymentMethod(ABC):
    @abstractmethod
    def process(self, transaction: Transaction) -> bool:
        pass


class UPIPayment(PaymentMethod):
    def __init__(self, upi_id: str, provider: UPIProvider):
        self.provider = provider

    def process(self, transaction: Transaction) -> bool:
        return self.provider.charge(transaction.amount)


class CardPayment(PaymentMethod):
    def __init__(self, card_number: str, provider: CardProvider):
        self.provider = provider

    def process(self, transaction: Transaction) -> bool:
        return self.provider.charge(transaction.amount)


class NetBankingPayment(PaymentMethod):
    def __init__(self, bank_name: str, provider: NetBankingProvider):
        self.provider = provider

    def process(self, transaction: Transaction) -> bool:
        return self.provider.charge(transaction.amount)


class PaymentService:
    def __init__(self, bank_gateway: BankGateway):
        self.bank_gateway = bank_gateway
        self.transactions = {}

    def create_transaction(self, amount: float) -> Transaction:
        transaction = Transaction(amount)
        self.transactions[transaction.transaction_id] = transaction
        return transaction

    # payment gateway comes after the transaction is created and payment method is selected. It processes the payment and updates the transaction status accordingly.
    def process_payment(self, transaction: Transaction, payment_method: PaymentMethod):
        if transaction.status == TransactionStatus.SUCCESS:
            raise RuntimeError("Transaction already completed")

        try:
            success = payment_method.process(transaction)
        except Exception as error:
            transaction.status = TransactionStatus.FAILED
            raise RuntimeError("Payment processing failed") from error

        if success:
            transaction.status = TransactionStatus.SUCCESS
            print(f"Payment successful: {transaction.transaction_id}")
        else:
            transaction.status = TransactionStatus.FAILED
            print(f"Payment failed: {transaction.transaction_id}")

        return success

    def retry(self, transaction: Transaction, payment_method: PaymentMethod):
        if transaction.status != TransactionStatus.FAILED:
            raise RuntimeError("Only failed transactions can be retried")

        transaction.status = TransactionStatus.PENDING
        return self.process_payment(transaction, payment_method)


# Backward-compatible name for existing code and interview terminology.
PaymentGateway = PaymentService

if __name__ == "__main__":
    bank = BankGateway(force_success=True)
    service = PaymentService(bank)

    transaction = service.create_transaction(500)
    upi_provider = UPIProvider("ishita@upi", bank)
    upi = UPIPayment("ishita@upi", upi_provider)

    service.process_payment(transaction, upi)
    print(transaction.status.value)
