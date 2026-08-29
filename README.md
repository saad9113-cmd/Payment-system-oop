# Payment System — Python OOP Demo

A small payment processing system that handles multiple payment methods
(Credit Card, UPI, Wallet, Bank Transfer) through one unified interface —
built to demonstrate core Object-Oriented Programming principles in Python.

## What it does

- Processes payments through different methods using a single shared interface
- Validates each payment (wallet balance, card expiry, minimum transfer amount)
- Logs every transaction attempt — success or failure — with a timestamp
- Supports refunds, restoring balance where applicable
- Adding a new payment type requires **zero changes** to existing code

## How to run

```bash
python3 payment_system.py
```

Sample output:
```
[Credit Card] Charged $250.00 to card ending 3456
[UPI] Paid $50.00 via john@upi
[Wallet] Paid $200.00, remaining balance $800.00
[Bank Transfer] Transferred $100.00 from account ending 0735 (IFSC: SBIC0001234)
Payment failed: Bank transfers must be at least $10.00

[Wallet] Refunded $200.00, new balance $1000.00
[Credit Card ending 3456] Refund acknowledged for $250.00

--- Transaction History ---
[2026-08-28 15:59:59] Credit Card ending 3456 | $250.00 | REFUNDED
[2026-08-28 15:59:59] UPI (john@upi) | $50.00 | SUCCESS
[2026-08-28 15:59:59] Wallet (balance: $800.00) | $200.00 | REFUNDED
[2026-08-28 15:59:59] Bank Transfer ending 0735 | $100.00 | SUCCESS
[2026-08-28 15:59:59] Bank Transfer ending 0735 | $5.00 | FAILED
```

## OOP Concepts Demonstrated

| Concept | Where |
|---|---|
| **Abstraction** | `PaymentMethod` (ABC) defines `pay()` and `get_details()` as required methods every payment type must implement |
| **Inheritance** | `CreditCardPayment`, `UpiPayment`, `WalletPayment`, `BankTransferPayment` all inherit from `PaymentMethod` |
| **Polymorphism** | `PaymentProcessor.process_payment()` calls `.pay()` on any payment type without knowing which one it is |
| **Encapsulation** | Sensitive data (`__card_number`, `__balance`, `__account_number`) is private — only changed through validated methods |
| **Method Overriding** | `WalletPayment.refund()` overrides the default `PaymentMethod.refund()` to actually restore balance |
| **Composition** | `Transaction` holds a reference to the `payment_method` object that created it — a "has-a" relationship |

## Design principle

The system follows the **Open/Closed Principle** — open to extension, closed
to modification. `BankTransferPayment` was added as a completely new class
without touching `PaymentMethod`, `PaymentProcessor`, or any other existing
class.

## Possible extensions

- Notification system triggered on payment success/failure
- Persistent storage (file or database) for transaction history
- Transaction retry logic
- A factory class for creating payment methods dynamically
