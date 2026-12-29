from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def process_payment(self):
        pass

class CreditCardPayment(Payment):
    def process_payment(self):
        print("Processing credit card payment")

class PayPalPayment(Payment):
    def process_payment(self):
        print("Processing PayPal payment")

class BankTransferPayment(Payment):
    def process_payment(self):
        print("Processing bank transfer payment")

# new payment method can be added without changing the existing code
class BitcoinPayment(Payment):
    def process_payment(self):
        print("Processing bitcoin payment")

"""
instead of having a one paymentprocess class with if...else conditions to handle different payment methods,
we can create a new payment method class and inherit from the Payment class.
then we can call the process_payment method on the new payment method class.
this is a good example of the open/closed principle.

class PaymentProcessor:
    def process_payment(self, payment_type: str):
        if payment_type == "credit_card":
            print("Processing credit card payment")
        elif payment_type == "paypal":
            print("Processing PayPal payment")
        elif payment_type == "bank_transfer":
            print("Processing bank transfer payment")
        elif payment_type == "bitcoin":
            print("Processing bitcoin payment")
        else:
            raise ValueError(f"Invalid payment type: {payment_type}")
"""

class PaymentProcessor:
    def process_payment(self, payment: Payemnt):
        payment.process_payment()

payment_processor = PaymentProcessor()
payment_processor.process_payment(CreditCardPayment())
payment_processor.process_payment(PayPalPayment())
payment_processor.process_payment(BankTransferPayment())
# calling new payment method
payment_processor.process_payment(BitcoinPayment())