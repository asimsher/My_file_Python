# glas = "ауоизыяюеё"
#
# while True:
#     word = input("введите слово ").lower()
#     a = 0  # Гласных
#     b = 0  # Согласных
#
#     for i in word:
#         if i in glas:
#             a += 1
#         else:
#             b += 1
#
#     total_letters = len(word)  # Жалпы тамгалар саны
#
#     # Проценттик катышты эсептөө
#     if total_letters > 0:
#         percent_vowels = (a / total_letters) * 100
#         percent_consonants = (b / total_letters) * 100
#     else:
#         percent_vowels = 0
#         percent_consonants = 0
#
#     print(f"Количество гласных: {a} ({percent_vowels:.1f}%)")
#     print(f"Количество согласных: {b} ({percent_consonants:.1f}%)")
#     print(f"Общее количество букв: {total_letters}")
#     print()
#
# class Bank:
#     def __init__(self):
#         # Кардарлардын маалыматтары: аты, ID, паролдор жана баланстар
#         self.customers = {
#             'erjan': {'id': 1, 'password': 'er', 'balance': 10},
#             'daniel': {'id': 2, 'password': 'da', 'balance': 10},
#             'amantur': {'id': 3, 'password': 'am', 'balance': 10}
#         }
#
#     def authenticate(self, user_id, password):
#         # Кардардын ID жана паролду текшерүү
#         for user, info in self.customers.items():
#             if info['id'] == user_id and info['password'] == password:
#                 return user
#         return None
#
#     def deposit(self, user, amount):
#         # Кардардын эсебине акча кошуу
#         if user in self.customers:
#             if amount > 0:
#                 self.customers[user]['balance'] += amount
#                 print(
#                     f"{user} кардарынын эсебине {amount} сом кошулду. Жаңы баланс: {self.customers[user]['balance']} сом.")
#             else:
#                 print("Акча положениеси туура эмес, оң сумма киргизиңиз.")
#         else:
#             print(f"{user} аты менен кардар табылбады.")
#
#     def withdraw(self, user, amount):
#         # Кардардын эсебинен акча алуу
#         if user in self.customers:
#             if amount > 0 and amount <= self.customers[user]['balance']:
#                 self.customers[user]['balance'] -= amount
#                 print(
#                     f"{user} кардарынын эсебинен {amount} сом алынды. Жаңы баланс: {self.customers[user]['balance']} сом.")
#             else:
#                 print("Баланс жетишсиз же туура эмес сумма.")
#         else:
#             print(f"{user} аты менен кардар табылбады.")
#
#     def __kill(self, user):
#         # Кардардын балансын нөлгө теңеген жашырылган метод
#         if user in self.customers:
#             self.customers[user]['balance'] = 0
#             print(f"{user} кардарынын балансы нөлгө теңелди.")
#         else:
#             print(f"{user} аты менен кардар табылбады.")
#
#     def __jackpot(self, user):
#         # Кардардын балансын 10 эсе көбөйткөн жашырылган метод
#         if user in self.customers:
#             self.customers[user]['balance'] *= 10
#             print(f"{user} кардарынын балансы 10 эсе көбөйтүлдү. Жаңы баланс: {self.customers[user]['balance']} сом.")
#         else:
#             print(f"{user} аты менен кардар табылбады.")
#
#     def merge_balance(self, user1, user2):
#         # Бир кардардын балансына башка кардардын балансын кошо турган метод
#         if user1 in self.customers and user2 in self.customers:
#             self.customers[user1]['balance'] += self.customers[user2]['balance']
#             self.customers[user2]['balance'] = 0
#             print(
#                 f"{user1} кардарынын балансына {user2} кардарынын балансы кошулду. Жаңы баланс: {self.customers[user1]['balance']} сом.")
#         else:
#             print("Кардарлардын бири же экөө тең табылбады.")
#
#     def status(self, user):
#         # Кардардын балансын көрсөтүү
#         if user in self.customers:
#             print(f"{user} кардарынын балансы: {self.customers[user]['balance']} сом.")
#         else:
#             print(f"{user} аты менен кардар табылбады.")
#
#
# # Тестирлөө
# bank = Bank()
#
# while True:
#     print("\n1. Кардардын ID жана паролун терүү")
#     print("2. Акча кошуу")
#     print("3. Акча алуу")
#     print("4. Кардардын балансын текшерүү")
#     print("5. Балансты бириктирүү")
#     print("6. Оюнду токтотуу")
#
#     choice = input("Аракет тандаңыз: ")
#
#     if choice == "1":
#         user_id = int(input("Сиздин ID: "))
#         password = input("Сиздин паролуңуз: ")
#         user = bank.authenticate(user_id, password)
#         if user:
#             print(f"Сиз кирдиңиз: {user}")
#         else:
#             print("ID же парол туура эмес.")
#
#     elif choice == "2":
#         user_id = int(input("Сиздин ID: "))
#         password = input("Сиздин паролуңуз: ")
#         user = bank.authenticate(user_id, password)
#         if user:
#             amount = float(input("Кошо турган суммаңызды киргизиңиз: "))
#             bank.deposit(user, amount)
#         else:
#             print("ID же парол туура эмес.")
#
#     elif choice == "3":
#         user_id = int(input("Сиздин ID: "))
#         password = input("Сиздин паролуңуз: ")
#         user = bank.authenticate(user_id, password)
#         if user:
#             amount = float(input("Алып жаткан суммаңызды киргизиңиз: "))
#             bank.withdraw(user, amount)
#         else:
#             print("ID же парол туура эмес.")
#
#     elif choice == "4":
#         user_id = int(input("Сиздин ID: "))
#         password = input("Сиздин паролуңуз: ")
#         user = bank.authenticate(user_id, password)
#         if user:
#             bank.status(user)
#         else:
#             print("ID же парол туура эмес.")
#
#     elif choice == "5":
#         user1 = input("Биринчи кардардын аты: ")
#         user2 = input("Экинчи кардардын аты: ")
#         bank.merge_balance(user1, user2)
#
#     elif choice == "6":
#         print("Кайра жолугушканча!")
#         break
#
#     else:
#         print("Туура эмес киргизүү.")
#

