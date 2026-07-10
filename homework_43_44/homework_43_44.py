#HW 43-44
# 1
# Створіть клас Проект з атрибутами:
#  назва
#  виділений кошторис
#  загальні витрати
#  чи завершений(за замовчуванням False)
#  час виконання(за замовчуванням 0 місяців)
#  список необхідних задач
# Додайте методи:
#  вивід інформації: назва, час виконання, необхідні
# задачі
#  добавити нову задачу
#  розбити задачу на під-задачі: передається назва задачі
# та список під-задач
#  виконати задачу, передається назва, час та ціна
# виконання
#  поповнення кошторису
# class Project:
#     def __init__(self, name, budget):
#         self.name = name
#         self.budget = budget
#         self.expenses = 0
#         self.is_finished = False
#         self.total_period = 0
#         self.tasks = []
#     def add_task(self, task):
#         self.tasks.append(task)
#     def split_task(self, task, subtasks):
#         if task in self.tasks:
#             self.tasks.remove(task)
#
#             for subtask in subtasks:
#                 self.tasks.append(subtask)
#     def complete_task(self, task, period, amount):
#         if task in self.tasks:
#             self.tasks.remove(task)
#         self.total_period += period
#         self.expenses += amount
#         self.is_finished = True
#     def add_budget(self, amount):
#         self.budget += amount
#
#     def show_info(self):
#         print("Name: " + self.name)
#         print("Budget: " + str(self.budget))
#         print("Expenses: " + str(self.expenses))
#         print("Tasks: " + str(self.tasks))
#         print("Total period: " + str(self.total_period))
#
# project = Project("Online_store", 100000)
#
# project.add_task("Design")
# project.add_task("Coding")
# project.show_info()
#
# project.split_task("Design", ["html", "css", "js"])
#
# project.show_info()
#


# 2
# Створіть клас Телефон з атрибутами:
#  максимальний обсяг пам’яті
# Практичне завдання
#  зайнята пам’ять
#  чи включений(за замовчуванням False)
#  встановлені додатки у вигляді словника, де ключ –
# назва додатку, значення – обсяг пам’яті
# Додайте методи:
#  вивести інформацію про використання пам’яті
#  видалити додаток
#  встановити новий додаток, якщо пам’яті достатньо
#  оновити додаток(нова версія може займати іншу
# кількість пам’яті)
#  запустити додаток, якщо він є і якщо телефон
# вкючений
#  включити телефон
#  виключити телефон
#
# class Phone:
#     def __init__(self, max_memory, taken_memory, is_on, apps):
#         self.max_memory = max_memory
#         self.taken_memory = taken_memory
#         self.is_on = False
#         self.apps = {}
#     def memory_info(self):
#         print(f"Memory used:{self.taken_memory}")
#         print(f"Memory left:{self.max_memory - self.taken_memory}")
#     def delete_app(self, app):
#         if app in self.apps:
#             size = self.apps.pop(app)
#             self.taken_memory -= size
#         else:
#             print(f"App {app} not found in apps")
#     def add_app(self, app_name, app_size):
#         if app_name in self.apps:
#             print(f"App {app_name} already exists in apps")
#         elif self.taken_memory + app_size > self.max_memory:
#             print(f"App {app_name} exceeds max memory")
#         else:
#             self.apps[app_name] = app_size
#             self.taken_memory += app_size
#             print(f"App {app_name} added to apps")
#     def update_app(self, app_name, app_size):
#         if app_name not in self.apps:
#             print(f"App {app_name} not found in apps")
#         elif self.taken_memory + app_size > self.max_memory:
#             print(f"App {app_name} exceeds max memory. Choose another version")
#         else:
#             self.taken_memory -= self.apps[app_name]
#             self.apps[app_name] = app_size
#             self.taken_memory += app_size
#             print(f"App {app_name} updated to apps")
#     def load_app(self, app_name):
#         if app_name not in self.apps:
#             print(f"App {app_name} not found in apps")
#         elif not self.is_on:
#             print("App cannot be loaded because your phone is off")
#         else:
#             print(f"App {app_name} is loaded! You can use it!")
#     def phone_on(self):
#         if self.is_on:
#             print("Phone is already on. No need to turn it on again")
#         else:
#             self.is_on = True
#             print("Phone is now off")
#     def phone_off(self):
#         if self.is_on:
#             self.is_on = False
#             print("Phone is off. You cannot use it for now")
#         else:
#             print("Your phone is already off. No need to turn it off again")
#
#
# my_phone = Phone(128, 0, False, {})
#
# my_phone.phone_on()
#
# my_phone.add_app("Telegram", 2)
# my_phone.add_app("Instagram", 5)
# my_phone.memory_info()





# 3
# Створіть клас Автомобіль з атрибутами:
#  марка
#  пробіг
#  рівень пального
#  витрата пального(л/км)
#  чи є справним(за замовчуванням True)
# Реалізуйте методи:
#  проїхати певну відстань, має змінитись пробіг та рівень
# пального, якщо автомобіль справний та достатньо
# пального
# З ймовірністю 40% автомобіль може зламатись
#  ремонт
#  поповнення пального
# import random
# class Car:
#     def __init__(self, brand, mileage, fuel_level, fuel_consumption, functions):
#         self.brand = brand
#         self.mileage = mileage
#         self.fuel_level = fuel_level
#         self.fuel_consumption = fuel_consumption
#         self.functions = True
#     def drive(self, distance):
#         if not self.functions:
#             print("You cannot drive. Your car is not functional.")
#
#         fuel_required = distance * self.fuel_consumption
#
#         if fuel_required > self.fuel_level:
#             print("You cannot drive. Your current fuel level is not enough.")
#
#         self.mileage -= distance
#         self.fuel_level -= fuel_required
#
#         print(f"Your car drove {distance} kilometers.")
#
#         if random.randint(1, 100) <= 40:
#             self.functions = False
#             print("The car has broken down!")
#
#     def refuel(self, liters):
#         self.fuel_level += liters
#         print(f"Your car was refuel with {liters} liters of fuel. Your level now is {self.fuel_level}.")
#
#     def repair(self):
#         self.functions = True
#         print("Your car works now")
#     def show_info(self):
#         print(f"Your cars brand {self.brand}")
#         print(f"Your cars mileage is {self.mileage}")
#         print(f"Your cars fuel level is {self.fuel_level}")
#         print(f"Your cars fuel consumption is {self.fuel_consumption}")
#         print(f"Does your car work: {self.functions}")
#


# 4
# Створіть клас Студент з атрибутами:
#  ім’я
#  словник з предметами, де ключ – назва предмету,
# значення – список оцінок
# Додайте методи:
#  додати новий предмет
#  видалити предмет
#  вчити предмет(якщо отримана оцінка, то додати про це
# інформацію)
#  отримати середню оцінку за конкретним предметом
#  вивести загальну інформацію: ім’я та список предметів
# з середніми оцінками
# class Student:
#      def __init__(self, name):
#          self.name = name
#          self.subjects = {}
#
#      def add_subject(self, subject):
#          if subject in self.subjects:
#              print(f"You have already taken your subject {subject}.")
#          else:
#              self.subjects[subject] = []
#
#      def delete_subject(self, subject):
#          if subject not in self.subjects:
#              print(f"You don't have this subject {subject}.")
#          else:
#              self.subjects.pop(subject)
#
#      def learn_subject(self, subject, grades):
#          if subject not in self.subjects:
#              print(f"You don't have this subject {subject}.")
#          else:
#              print(f"This subject is being learned {subject}.")
#              self.subjects[subject].append(grades)
#              print(f"You have learned this subject {subject}.And got these grades: {grades}.")
#      def average_grade(self, subject):
#          if subject not in self.subjects:
#             print(f"You don't have this subject {subject}.")
#             return None
#
#          grades = self.subjects[subject]
#          average = sum(grades) / len(grades)
#          return average
#      def show_info(self):
#          for key, value in self.subjects.items():
#              print(f"{key}: {value}")
#              average = self.average_grade(key)
#              print(f"Average Grade on {key}: {average}")

# 5
# Створіть клас Магазин з атрибутами:
#  назва
#  заробіток
#  словник з товарами, де ключ – назва товару, значення –
# кількість на складі
#  словник з товарами, де ключ – назва товару, значення –
# ціна
# Додайте методи:
#  вивід інформації: назва та список доступних товарів
#  поповнення складу певним товаром(може бути новий)
#  оформлення замовлення, якщо товар у достатній
# кількості доступний
# class Store:
#     def __init__(self, name, revenue, items_amount, items_price):
#         self.name = name
#         self.revenue = revenue
#         self.items_amount = {}
#         self.items_price = {}
#     def show_av_items(self):
#         for key, value in self.items_price.items():
#             print(f"{key}: {value}")
#     def add_item(self, item_name, price, quantity):
#         self.items_price[item_name] = price
#         self.items_amount[item_name] = quantity
#     def make_order(self, item_name, quantity):
#         if item_name in self.items_amount and quantity < self.items_amount[item_name]:
#            self.items_amount[item_name] -= quantity
#            print(f"You made your order. {self.items_amount[item_name]} is on its way to you")
#         elif quantity == self.items_amount[item_name]:
#            self.items_amount.pop(item_name)
#            print(f"You made your order. {self.items_amount[item_name]} is on its way to you. But no more is left")
#         elif quantity > self.items_amount[item_name]:
#            print(f"Only {self.items_amount[item_name]} items are available. But no more are left."
#                  f" You can order {quantity - self.items_amount[item_name]} less items than the amount you added")
#         else:
#             print(f"{item_name} not available. Try something else")
#