from abc import ABC, abstractmethod
from datetime import datetime
from enum import Enum


class PaymentMethod(ABC):
    def pay(self, amount):
        pass

    @abstractmethod
    def get_details(self):
        pass

    def refund(self, transaction):
        print(f"[{self.get_details()}] Refund Acknowledged for ${transaction.amount:.2f}")
        return True


class CreditCardPayment(PaymentMethod):
    def __init__(self, card_number, expiry_year):
        self.__card_number = card_number
        self.__expiry_year = expiry_year

    def pay(self, amount):
        if self.__expiry_year < datetime.now().year:
            raise ValueError("Card is Expired")
        if amount <= 0:
            raise ValueError("Amount must be Positive")
        print(f"[Credit card] charged ${amount:.2f} to card ending {self.__card_number[-4:]}")
        return True

    def get_details(self):
        return f"credit card ending {self.__card_number[-4:]}"


class UpiPayment(PaymentMethod):
    def __init__(self, upi_id):
        self.__upi_id = upi_id

    def pay(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        print(f"[UPI] Paid ${amount:.2f} via {self.__upi_id}")
        return True

    def get_details(self):
        return f"UPI ({self.__upi_id})"


class WalletPayment(PaymentMethod):
    def __init__(self, balance):
        self._balance = balance

    def pay(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be Positive")
        if amount > self._balance:
            raise ValueError(
                f"Insufficient Balance "
                f"have ${self._balance:.2f}, need ${amount:.2f}"
            )
        self._balance -= amount
        print(
            f"[wallet] paid ${amount:.2f} remaining balance "
            f"{self._balance:.2f}"
        )
        return True

    def get_details(self):
        return f"wallet (balance: ${self._balance:.2f})"

    def refund(self, transaction):
        self._balance += transaction.amount
        print(
            f"[Wallet] Refunded ${transaction.amount:.2f} "
            f"new balance ${self._balance:.2f}"
        )
        return True


class BankTransferPayment(PaymentMethod):
    def __init__(self, account_number, ifsc_code):
        self.__account_number = account_number
        self.__ifsc_code = ifsc_code

    def pay(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be Positive")
        if amount < 10:
            raise ValueError("Amount transfer must be at least $10.00")
        print(
            f"[Banktransfer] Transferred ${amount:.2f} from account "
            f"ending {self.__account_number[-4:]} (IFSC: {self.__ifsc_code})"
        )
        return True

    def get_details(self):
        return f"bankTransfer ending {self.__account_number[-4:]}"


class TranscationStatus(Enum):
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    REFUNDED = "REFUNDED"


class Transaction:
    def __init__(
        self,
        method_details,
        amount,
        payment,
        status,
        payment_method,
        Timestamp
    ):
        self.method_details = method_details
        self.amount = amount
        self.status = status
        self.timestamp = Timestamp
        self.payment_method = payment_method

    def __str__(self):
        return (
            f"[{self.timestamp:%Y-%m-%d-%H-%M-%S}] "
            f"{self.method_details} ${self.amount:.2f} "
            f"{self.status.value}"
        )


class PaymentProcessor:
    def __init__(self):
        self.__history = []

    def process_payment(self, payment_method: PaymentMethod, amount):
        try:
            payment = payment_method.pay(amount)
            txn = Transaction(
                payment_method.get_details(),
                amount,
                payment,
                TranscationStatus.SUCCESS,
                payment_method,
                datetime.now()
            )
        except ValueError as e:
            print(f"Payment Failed: {e}")
            txn = Transaction(
                payment_method.get_details(),
                amount,
                False,
                TranscationStatus.FAILED,
                payment_method,
                datetime.now()
            )

        self.__history.append(txn)
        return txn

    def refund_payment(self, transaction):
        if transaction.status != TranscationStatus.SUCCESS:
            print(
                f"Cannot refund the transaction that is "
                f"{transaction.status.value}"
            )
            return False

        transaction.payment_method.refund(transaction)
        transaction.status = TranscationStatus.REFUNDED
        return True

    def print_history(self):
        print("\n--- Transaction History ---")
        for txn in self.__history:
            print(txn)


if __name__ == "__main__":
    processor = PaymentProcessor()

    card = CreditCardPayment("91136907359346", expiry_year=2029)
    upi = UpiPayment("Saad@upi")
    wallet = WalletPayment(balance=1000)
    bank = BankTransferPayment("9113690735", "SBICOOO01234")

    txn1 = processor.process_payment(card, 250)
    txn2 = processor.process_payment(card, 50)
    txn3 = processor.process_payment(card, 30)

    processor.process_payment(wallet, 200)

    txn5 = processor.process_payment(bank, 100)
    processor.process_payment(bank, 5)

    print()

    processor.refund_payment(txn3)
    processor.refund_payment(txn1)

    processor.print_history()