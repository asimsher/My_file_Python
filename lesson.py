# # class Human:  # класс - (шаблон нашего объекта)
# #
# #     brain = True  # аргументы на уровне класса
# #     hearth = True
# #
# #     def __init__(self, name, age):  # конструктор класса
# #         self.name = name
# #         self.age = age
# #
# #     def hello_people(self):  # метод
# #         return f"{self.name} привет, тебе {self.age} лет"
# #
# #     def chage_age(self):
# #         if self.age >= 18:
# #             print(f"ты совершелетний {self.age} тебя можна")
# #         else:
# #             print(f"ты малолетний {self.age} тебя нельзя")
# #
# #
# # bektur = Human("bektur", 14)  # объект
# # Azamat = Human("Azamat", 18)
# #
# # print(Human.hello_people(bektur))
# # print(Human.chage_age(bektur))
# # print(Human.hello_people(Azamat))
# # print(Human.chage_age(Azamat))
#
#
# class InstallmentPlan:
#     def __init__(self, price):
#         self.price = price
#
#     def calculate_total_cost(self):
#         return self.price
#
#
# class FixedInstallment(InstallmentPlan):
#     def __init__(self, price, months):
#         super().__init__(price)
#         self.months = months
#
#     def calculate_total_cost(self):
#         return self.price * self.months
#
#
# class VariableInstallment(InstallmentPlan):
#     def __init__(self, price, months, interest_rate):
#         super().__init__(price)
#         self.months = months
#         self.interest_rate = interest_rate
#
#     def calculate_total_cost(self):
#         total_cost = self.price * self.months
#         total_cost += total_cost * (self.interest_rate / 100)
#         return total_cost
#
#
# fixed_plan = FixedInstallment(price=1000, months=12)
# variable_plan = VariableInstallment(price=1000, months=12, interest_rate=5,)
#
# print("Туруктуу Бөлүштүрүү Жалпы Наркы:", fixed_plan.calculate_total_cost())
# print("Өзгөрүлмө Бөлүштүрүү Жалпы Наркы:", variable_plan.calculate_total_cost())
#
#
#
#
#
#

# def simple_multiplication(number):
#     if number % 2 == 0:
#         return number * 8
#     else:
#         return number * 9
#
# print(simple_multiplication(4))

# def simvol(soz):
#     if i in
#
# print( simvol( 'aaabbcccca' ) )
#
# '''
# 'aaabbcccca'
# 'a3b2c4a1'
#
# '''