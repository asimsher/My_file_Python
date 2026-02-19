# class Cat:
#     def __init__(self, name, age, hunger=50, energy=50, mood="Бактылуу"):
#         self.name = name
#         self.age = age
#         self.hunger = hunger
#         self.energy = energy
#         self.mood = mood
#
#     def update_mood(self):
#         if self.hunger == 100:
#             self.mood = "өтө алсыз"
#         elif self.energy <= 30:
#             self.mood = "чарчаган"
#         else:
#             self.mood = "Бактылуу"
#
#     def eat(self):
#         self.hunger -= 5
#         self.energy += 5
#         self.update_mood()
#         print(f"{self.name} жеди, ал азыр ток, \nМаанайы: {self.mood}")
#
#     def sleep(self):
#         if self.energy == 100:
#             self.energy += 5
#             self.hunger -= 5
#             if self.hunger < 100:
#                 self.hunger = 0
#             print(f"{self.name}, уктагысы келип жатат, \nМаанайы: {self.mood}")
#         else:
#             print(f"{self.name} уктагыса келбейт. ")
#
#     def play(self):
#         if self.energy > 20 and self.hunger < 80:
#             self.energy += 5
#             self.hunger -= 5
#             print(f"{self.name}, ойноп, көңүл ачып, чарчадым, \nМаанайы: {self.mood}")
#         else:
#             print(f"{self.name}  ойногусу келип жатат.")
#
#     def status(self):
#         print(f"Аты: {self.name}")
#         print(f"Жашы: {self.age}")
#         print(f"Курсагы: {self.hunger}%")
#         print(f"Энергиясы: {self.energy}%")
#         print(f"Маанайы: {self.mood}")
#
#
# my_cat = Cat("Том", 3)
#
# while True:
#     print("Томдун эмне кылуусун каалайсыз?  ")
#     print("1. Тамактануу  ")
#     print("2. Уйкто  ")
#     print("3. Ойноо  ")
#     print("4. Статусун текшерүү   ")
#     print("5. Оюнду токтоту: ")
#
#     choice = input("Аракет тандаңыз:")
#
#     if choice == "1":
#         my_cat.eat()
#     elif choice == "2":
#         my_cat.sleep()
#     elif choice == "3":
#         my_cat.play()
#     elif choice == "4":
#         my_cat.status()
#     elif choice == "5":
#         print("Дагы ойногула биз сени күтүп жатабыз!!!")
#         break
#     else:
#         print("Туура эмес киргизүү, мышык сизге таарынды.")

#
# class Bank:
#     def __init__(self, name, balance=0):
#         self._name = name
#         self._balance = balance
#
#     def mondeyX(self, amount):
#         if amount > 0:
#             self._balance += amount
#             print(f"Эсебиңизге {amount} сом кошулду. Сизде эсебиңиз: {self._balance} сом.")
#         else:
#             print("Акча болушу керек.")
#
#     def __kill(self, amount):
#         if 0 < amount <= self._balance:
#             self._balance -= amount
#             print(f"Сиздин эсебиңизден {amount} сом алынды.\nСиздин эсебиңиз: {self._balance} сом.")
#         else:
#             print("Баланс жетишсиз же туура эмес сумма.")
#
#     def __jackpot(self):
#         self._balance *= 10
#         print(f"Баланс 10 эсе көбөйтүлдү.\nСиздин эсебиңиз : {self._balance} сом.")
#
#     def merge_balance(self, other):
#         if isinstance(other, Bank):
#             self._balance += other._balance
#             other._balance = 0
#             print(f"Баланс бириктирилди. Жаңы баланс: {self._balance} сом.")
#         else:
#             print("Мурда белгиленген объекти Bank классынын объектиси болуусу керек.")
#
#     def status(self):
#         print(f"Баланс: {self._balance}")
#
# my_account = Bank("Azim Sher", 100)
#
# while True:
#     print("\n1. Эсебиңизди караңыз")
#     print("2. Акча кошуңуз")
#     print("3. Акча алыныз")
#     print("4. Джекпот алуу")
#     print("5. Акчаны бириктирүү")
#     print("6. Картаны жабуу")
#
#     choice = input("Аракет тандаңыз: ")
#
#     if choice == "1":
#         my_account.status()
#     elif choice == "2":
#         amount = int(float(input("Кошо турган суммаңызды киргизиңиз: ")))
#         my_account.mondeyX(amount)
#     elif choice == "3":
#         amount = int(float(input("Алып жаткан суммаңызды киргизиңиз: ")))
#         my_account.kill(amount)
#     elif choice == "4":
#         my_account.__jackpot()
#     elif choice == "5":
#         other_account = Bank("Other", 100)
#         my_account.merge_balance(other_account)
#     elif choice == "6":
#         print("Иштеткениңиз үчүн чоң рахмат!")
#         break
#     else:
#         print("Туура эмес киргизүү.")

# """
# Ооп (объектно-ориентированное программирование) кыргызча объектке багытталган программалоо деп аталат.
#  Бул программалоо парадигмасы маалыматтарды жана ал маалыматтар менен иштөөчү ыкмаларды бирге топтоштурууну билдирет.
#   Объектке багытталган программалоонун негизги принциптери төмөнкүлөр:
#
# Инкапсуляция (Калкалоо): Объекттин ички иштөөсүн жашыруу жана маалыматтарга кирүүнү атайын ыкмалар аркылуу гана
# камсыздоо. Бул принцип маалыматты коргоого жана объект менен өз ара аракеттенүүнү жөнөкөйлөтүүгө жардам берет.
#
# Наследование (Мурас алуу): Жаңы класстарды эски класстардан түзүү мүмкүнчүлүгү.
#  Бул кодду кайра колдонууга жана функционалды кеңейтүүгө мүмкүндүк берет.
#   Эски класстан мурас алган класстарды туунду класстар деп аташат.
#
# Полиморфизм (Көп формалууулук): Объекттердин көп түрдүүлүгүн кабыл алуу мүмкүнчүлүгү.
#  Полиморфизм ар кандай класстардын объекттерин бир эле интерфейс аркылуу колдонууга мүмкүндүк берет,
#   бул өз кезегинде кодду жөнөкөйлөтөт.
#
# Абстракция (Жөнөкөйлөтүү): Объекттин иштөө кыйынчылыктарын жашыруу жана жөнөкөй интерфейсти гана камсыздоо.
# Абстракция объекттин эмне жасаганын түшүнүүгө жардам берет, анын кандай жасаганы менен алек болууну жеңилдетет
# """
#
#
# class InstallmentPlan:
#     def __init__(self, price):
#         self.price = price
#
#     def calculate_total_cost(self):
#         return self.price
#
# class FixedInstallment(InstallmentPlan):
#     def __init__(self, price, months):
#         super().__init__(price)
#         self.months = months
#
#     def calculate_total_cost(self):
#         return self.price
#
# class VariableInstallment(InstallmentPlan):
#     def __init__(self, price, months, interest_rate):
#         super().__init__(price)
#         self.months = months
#         self.interest_rate = interest_rate
#
#     def calculate_total_cost(self):
#         return self.price * (1 + self.interest_rate / 100)
#
# fixed_plan = FixedInstallment(10000, 12)  # Рассрочка на 12 месяцев
# variable_plan = VariableInstallment(10000, 12, 10)  # Рассрочка на 12 месяцев с 10% процентом
#
# # Вызов метода calculate_total_cost() для каждого объекта
# print(f"Общая стоимость для фиксированного плана: {fixed_plan.calculate_total_cost()}")
# print(f"Общая стоимость для переменного плана: {variable_plan.calculate_total_cost()}")

# def change_number(numbers):
#     return tuple((num * 10) for num in reversed(numbers))
#
#
# print(change_number([4, 5, 6, 3]))
#
# # (30, 60, 50, 40)
#
# def number_change():
#     while True:
#         # Киргизүү маанисин алуу, int'ке айландыруу жана боштуктарды тазалоо
#         try:
#             n = int( input().strip() )
#         except ValueError:
#             # Киргизүү сан болбосо ката жөнүндө билдирүү
#             print( "Ката: Сураныч, бүтүн сан киргизиңиз." )
#             return
#
#         # 1. n так сан болсо
#         # n % 2 != 0 - Санды 2ге бөлгөндө калдыгы 0 болбосо (Так сан)
#         if n % 2 != 0:
#             print( "Weird" )
#
#         # 2. n жуп сан болсо
#         else:
#             # 2.а. Жуп жана 2ден 5ке чейин (2, 4)
#             if 2 <= n <= 5:
#                 print( "Not Weird" )
#
#             # 2.б. Жуп жана 6дан 20га чейин (6, 8, 10, 12, 14, 16, 18, 20)
#             elif 6 <= n <= 20:
#                 print( "Weird" )
#
#             # 2.в. Жуп жана 20дан чоң (22, 24, ...)
#             elif n > 20:
#                 print( "Not Weird" )
#
#             # 2.г. Башка учурлар (Мисалы, n=0, бирок бул Constraints'ке кирбейт)
#             else:
#                 pass


            # Функцияны чакыруу



