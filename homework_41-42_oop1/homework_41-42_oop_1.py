
#HW 41-42
# Завдання 1
# Створіть клас Cart(кошик клієнта магазину) з атрибутами
# client(ім’я клієнта) та items(список товарів).
# Додайте метод який додає новий товар до кошика
# Додайте метод який видаляє товар з кошика
# Додайте метод для виведення інформації про кошик
#
# class Cart:
#     def __init__(self, client, items=None):
#         self.client = client
#         self.items = items if items is not None else []
#
#     def add_item(self, item):
#         self.items.append(item)
#     def remove_item(self, item):
#         if item in self.items:
#             self.items.remove(item)
#         else:
#             print(f"Item '{item}' not found in cart")
#     def show_items(self):
#         print(f"client: {self.client}, items: {self.items}")
#
# cart = Cart("Me")
#
# cart.add_item("BMW")
# cart.add_item("Mercedes")
# cart.add_item("Nissan")
#
# cart.show_items()
# cart.remove_item("Mercedes")
# cart.show_items()


# Завдання 2
# Створіть клас Phone з атрибутами number та battery_level.
# Додайте метод який зменшує заряд телефона(на скільки
# зменшити відсотків передається як параметр), якщо він
# опуститься нижче 20%, вивести повідомлення
# Додайте метод для виведення інформації про телефон.

# class Phone:
#     def __init__(self, number, battery_level):
#         self.number = number
#         self.battery_level = battery_level
#     def decrease_battery(self, percent):
#         self.battery_level = self.battery_level - percent
#
#         if self.battery_level < 0:
#             self.battery_level = 0
#         if self.battery_level < 20:
#             print("Your battery level is too low")
#
#     def show_info(self):
#         print(self.number)
#         print(self.battery_level)
#
# my_phone = Phone("+380980456852", 50)
# my_phone.show_info()
# my_phone.decrease_battery(40)
# my_phone.show_info()
