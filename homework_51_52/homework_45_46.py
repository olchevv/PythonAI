
# Завдання 1
# Створіть наступні класи:
#  CreditCardPayment – атрибути currency
#  PayPalPayment – атрибути currency
#  CryptoPayment – атрибути currency
# Методи:
#  pay(amount) – виводить повідомлення
# o CreditCardPayment – оплата карткою {amount}{currency}
# o PayPalPayment – оплата PayPal {amount}{currency}
# o CryptoPayment – оплата криптогаманцем {amount}{currency}
# Напишіть функцію create_payment() яка запитує у
# користувача тип рахунку та потрібні атрибути і повертає
# об’єкт.
# Створіть декілька рахунків, добавте їх у список та для
# кожної викличте відповідні методи.
#
# class CreditCardPayment:
#     def __init__(self, currency):
#         self.currency = currency
#     def pay(self, amount):
#         print(f"Payment by card: {amount} {self.currency}")
# class PayPalPayment:
#     def __init__(self, currency):
#         self.currency = currency
#     def pay(self, amount):
#         print(f"Payment by PayPal: {amount} {self.currency}")
#
#
# class CryptoPayment:
#     def __init__(self, currency):
#         self.currency = currency
#     def pay(self, amount):
#         print(f"Payment by CryptoWallet: {amount} {self.currency}")
#
# def create_payment():
#     choice = input("By which method would you like to pay? (ONLY card/paypal/crypto)").lower()
#
#     currency = input("What currency would you like to pay?").lower()
#
#     match choice:
#        case "card":
#            return CreditCardPayment(currency)
#        case "paypal":
#             return PayPalPayment(currency)
#        case "crypto":
#             return CryptoPayment(currency)
#        case _:
#             return None
#
# payments = []
#
# for i in range(1):
#     payment = create_payment()
#     if payment is not None:
#         payments.append(payment)
#
# for payment in payments:
#     amount = int(input("Enter the amount:"))
#     payment.pay(amount)
