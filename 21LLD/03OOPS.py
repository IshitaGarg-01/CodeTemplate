"""
Encapsulation:
    Hide state, expose behaviour. Make fields private and provide getter, setter instead.
"""

"""
Abstraction:
    Define interfaces for variations. Multiple payment options? different vehicle type? create a interface
"""

class PaymentMethod(ABC):
    @abstract_method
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

class PaymentProcessor:
    def __init__(self, payment_method: PaymentMethod):
        self.payment_method = payment_method

    def process_payment(self, amount: float):
        self.payment_method.process(amount)


"""
Polymorphism:
    Like a parent class can have multiple children classes with different behaviours. let them handle themselves, no type checking.
    above implementation is a good example of polymorphism, (if the PaymentMethod is not a abstract class)
"""


"""
Inheritance:
    compose behaviour, don't inherit it. Reach for interfaces first, use inheritance only when sharing stable implementation. (because changing base class breaks all the children classes)
"""

