# glas = "ауоизыяюеё"
#
# while True:
#     word = input("введите слово ").lower()
#     a = 0
#     b = 0
#
#     for i in word:
#         if i in glas:

#         else:
#             b += 1
#
#     print(f"Количество гласных {a}\nКоличество согласных {b}")
#     print(len(word))
#     print()

########################################################################################

# glas = "ауоизыяюеё"
#
# while True:
#     word = input("введите слово ").lower()
#     a = 0
#     b = 0
#     for i in word:
#         if i in glas:
#             a += 1
#         else:
#             b += 1
#
#     total_letters = len(word)
#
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
#######################################################################################################################
# words = [True, False, 12, -56, "python", "Java", 3.45]
#
# del words[4]
#
#
# words[2], words[5] = words[5],words[2]
#
#
#
# words[3], words[4] = words[4], words[3]
# print(words)
#
# words.index(   )
# """
# 1) удаляем слово "python"
# 2) меняем местами "Java" и 12
# 3) -56 надо изменить на слово "python"
# 4) добавить в список число 34 между словами True и Falseм
# """
# # 1) Данный список
# from typing import List, Any
############################################################################################
# data_list = ['h', 6.13, 'C', 'e', 'T', True, 'k', 'e', 3, 'e', 1, 'g']
#
# letters = []
# numbers = []
#
# for item in data_list:
#     if isinstance(item, str):
#         letters.append(item)
#     else:
#         numbers.append(item)
#
# numbers.remove(6.13)
# if True in numbers:
#     numbers.remove(True)
#     letters.append(True)
#
# index_of_3 = numbers.index(3)
# numbers.insert(index_of_3 + 1, 2)
#
# numbers.sort()
# letters.reverse()
#
# if len(letters) >= 2:
#     letters[0], letters[1] = letters[1], letters[0]
#
# print("letters:", letters)
# print("numbers:", numbers)


# "не изменьяемная"

#
# objects = (True, 6.13, "python", 12)
# objects = list(objects)
# objects.remove("python")
#
#
# objects = list(objects)
# objects.append("Java")
#
# objects = list(objects)
# print(objects)
###################################################################################################################

#
#  "словарь"
#  key : value
#
# stududent = {
#     "name ":"gh"
# }
                                #######################################################################################

#
# students = {
#     'Айбек': [5, 4, 3],
#     'Бурул': [4, 5, 5],
#     'Гульназ': [3, 4, 2],
#     'Дастан': [5, 5, 5],
#     'Элиза': [4, 3, 5]
# }
#
# excellent_students = []
# good_students = []
# bad_students = []
#
#
# for student,grades in students.items():
#     average = sum(grades) / len(grades)
#
#     if average == 5:
#         excellent_students.append(student)
#     elif 4 <= average < 5:
#         good_students.append(student)
#     else:
#         bad_students.append(student)
#
#
# print("Өтө жакшы окуучу:", excellent_students)
# print("Жакшы окуучу:", good_students)
# print("Жаман окуучу:", bad_students)
########################################################################################################

#
#
# a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
#
# b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
#
# c = []
#
# for i in a:
#      if i in b:
#          c.append(i)
#
# print(c)
###########################################################################################
#
# def send_hello(name, age):
#     if age <= 18:
#
#
#
# send_hello("Azim Sher",  15)
# #############################################################################################
#
# def reverse_words(word):
#     words = word.split()
#
#     reversed_words = [word[::-1] for word in words]
#     return ''.join(reversed_words)
#
#
# reversed_word = reverse_words(input("Введите словa:  "))
#
# print(reversed_word)
#####################################################################################
# num = int(input("Введите число: "))
#
# def int_to_roman(number):
#     val = [
#         1000, 900, 500, 400,
#         100, 90, 50, 40,
#         10, 9, 5, 4,
#         1
#     ]
#     syms = [
#         "M", "CM", "D", "CD",
#         "C", "XC", "L", "XL",
#         "X", "IX", "V", "IV",
#         "I"
#     ]
#     roman_num = ''
#     i = 0
#     while number > 0:
#         for _ in range(number // val[i]):
#             roman_num += syms[i]
#             number -= val[i]
#         i += 1
#     return roman_num
#
#
# if num > 3999:
#     print("Вы ввели число которое больше 3999. Запустите заново.")
# else:
#     print(int_to_roman(num))
# ##############################################################################################
# def students(name, age, mark):
#     print(f"{name}, привет")
#     if age >= 18:
#         print("ты прошел")
#     else:
#         print("ты не прошел тебе всего лишь", age)
#
#
# name = input("введите имя ")
# age = int(input("введите возраст "))
# mark_student = int(input("оценка "))
#
# students(name, age, mark_student)
###################################################################################################3
#
# data = {
#     'erjan': 3,
#     'daniel': 5,
#     'amantur': 4
# }
#
#
# def find_student(name):
#     if name in data.keys():
#         return True
#     return False
#
#
# def add(name, rate):
#     if not find_student(name):
#         if 1 <= rate <= 5:
#             data[name] = rate
#         else:
#             print("оценка должна быть от 1 до 5")
#     else:
#         print("такой студент уже есть")
#
#
# def delete(name):
#     if find_student(name):
#         del data[name]
#
#
# def edit(name, new_name):
#     if find_student(name):
#         data[new_name] = data.pop(name)
#
# add("bektur", 4)
# delete("amantur")
# edit("erjan", "azimsher")
# print(data)
#################################################################################################
#  Контакттардын тизмеси
# contacts = [
#     {'name':  'Geeks', 'phone': '0507052018'},
#     {'name':  'Куткаруу кызматы', 'phone': '911'},
#     {'name':  'Өрт кызматы', 'phone': '101'},
# ]
#
# 1
#
# # Жаңы контакт кошуу үчүн функция
# def create(name, phone):
#     for contact in contacts:
#         if contact['name'] == name and contact['phone'] == phone:
#             print("Мындай контакт бар.")
#             return
#     contacts.append({'name': name, 'phone': phone})
#     print("Контакт кошулду.")
#
#
# # Контакты түзөтүү үчүн функция
# def edit(old_name):
#     for contact in contacts:
#         if contact['name'] == old_name:
#             new_name = input("Жаңы аталышты киргизиңиз: ")
#             new_phone = input("Жаңы номерди киргизиңиз: ")
#             for existing_contact in contacts:
#                 if ((existing_contact['name'] == new_name and existing_contact != contact) or
#                         existing_contact['phone'] == new_phone):
#                     print("Мындай аталыш же номер бар.")
#                     return
#             contact['name'] = new_name
#             contact['phone'] = new_phone
#             print("Контакт өзгөртүлдү.")
#             return
#     print("Контакт табылган жок.")
#
#
# # Контактты өчүрүү үчүн функция
# def delete(name):
#     for contact in contacts:
#         if contact['name'] == name:
#             contacts.remove(contact)
#             print("Контакт өчүрүлдү.")
#             return
#     print("Контакт табылган жок.")
#
#
# # Бардык контакттарды көрсөтүү үчүн функция
# def show_contacts():
#     if contacts:
#         print("Контакттардын тизмеси:")
#         for contact in contacts:
#             print(f"контакт: {contact['name']}, Номери: {contact['phone']}")
#
#
# # Негизги программа функциясы
# def main():
#     while True:
#         print("\nКомандалар:")
#         print("1: Бардык контакттарды көрсөтүү")
#         print("2: Контакт кошуу")
#         print("3: Контактты өзгөртүү")
#         print("4: Контактты өчүрүү")
#         print("5: Чыгуу")
#
#         command = input("Команданы тандаңыз: ")
#
#         if command == '1':
#             show_contacts()
#         elif command == '2':
#             name = input("контактын атын киргизиңиз: ")
#             phone = input("Номерди киргизиңиз: ")
#             create(name, phone)
#         elif command == '3':
#             name = input("Өзгөрткүңүз келген контакттын аталышын киргизиңиз: ")
#             edit(name)
#         elif command == '4':
#             name = input("Өчүргүңүз келген контакттын аталышын киргизиңиз: ")
#             delete(name)
#         elif command == '5':
#             print("Программа жабылды.")
#             break
#         else:
#             print("Туура эмес команда. Кайрадан аракет кылыңыз.")
#
#
# # Программаны ишке киргизүү
# if __name__ == "__main__":
#     main()
############################################################################################################
# from random import randint
#
# random_number = randint(1, 100)
# c = 0
#
# while True:
#     c += 1
#     if c <= 6:
#         user = int(input("введите число "))
#         if user > random_number:
#             print(f"загаданное число меньше чем {user}")
#             if randint == 100:
#                 print("..")
#         elif user < random_number:
#             print(f"загаданное число больше чем {user}")
#         elif user == random_number:
#             print(f"ты выиграл это было число {random_number}")
#             break
#     else:
#         print(f"ты проиграл у тебя было число {random_number}")
#         break
# ################################################################################################################
# class Human:  # класс - (шаблон нашего объекта)
#
#     brain = True  # аргументы на уровне класса
#     hearth = True
#
#     def __init__(self, name, age):  # конструктор класса
#         self.name = name
#         self.age = age
#
#     def hello_people(self):  # метод
#         return f"{self.name} привет, тебе {self.age} лет"
#
#     def chage_age(self):
#         if self.age >= 18:
#             print(f"ты совершелетний {self.age} тебя можна")
#         else:
#             print(f"ты малолетний {self.age} тебя нельзя")
#
#
# bektur = Human("bektur", 14)  # объект
# Azamat = Human("Azamat", 18)
#
# print(Human.hello_people(bektur))
# print(Human.chage_age(bektur))
# print(Human.hello_people(Azamat))
# print(Human.chage_age(Azamat))
#########################################################################
# class SuperHero:
#     people = 'people'
#
#     def __init__(self, name, nickname, superpower, health_points, catchphrase):
#
#         self.name = name
#         self.nickname = nickname
#         self.superpower = superpower
#         self.health_points = health_points
#         self.catchphrase = catchphrase
#
#     def print_name(self):
#         print(f"Баатардын аты: {self.name}")
#
#     def double_health(self):
#         self.health_points *= 3
#
#     def magic_method(self):
#         print(f"Nickname: {self.nickname},\nSuperpower: {self.superpower}, \nHealth Points: {self.health_points}")
#
#
# hero = SuperHero("  Invisiblebot", "InvisStark", "An invisible, entry-level flying robot.", 1000, "I am  invisible
# Man")
#
# hero.print_name()
# hero.double_health()
# hero.magic_method()
########################################################################################################
# """ ""
#  наследование -  наследование от родителного класса к дочерней
#  инкапсуляция - защищённые класса (методы)
#  полиморфизм - изменять методы от наследованного класса
#
#  магические методы (__init__, __str__, __len__)
#   """ ""
# #############################################################################################################
#
# #
# class SuperHero:
#     people = "SuperHero"
#     def __init__(self, name, nickname, superpower, health_points, catchphrase):
#         self.name = name
#         self.nickname = nickname
#         self.superpower = superpower
#         self.health_points = health_points
#         self.catchphrase = catchphrase
#
#     def print_name(self):
#         return f"name:  {self.name}"
#
#     def double_health(self):
#         self.health_points *= 2
#
#     def __str__(self):
#         return (f"Nickname: {self.nickname},\n"
#                 f"Superpower: {self.superpower},\n")
#
#     def __len__(self):
#         return len(self.catchphrase)
#
#
# class Superboy(SuperHero):
#     people = "Superboy"
#     def __init__(self, name, nickname, superpower, health_points, catchphrase):
#         super().__init__(name, nickname, superpower, health_points, catchphrase)
#
#     def print_name(self):
#         return f"name:  {self.name}"
#
#     def double_health(self):
#         self.health_points *= 2
#
#     def __str__(self):
#         return (f"Nickname: {self.nickname},\n"
#                 f"Superpower: {self.superpower},\n")
#
#     def __len__(self):
#         return len(self.catchphrase)
#
#
# class AirHero(SuperHero):
#     air_property = "Wings"
#
#     def __init__(self, name, nickname, superpower, health_points, catchphrase, damage=0, fly=False):
#         super().__init__(name, nickname, superpower, health_points, catchphrase)
#         self.damage = damage
#         self.fly = fly
#
#     def double_health(self):
#         super().double_health()
#         self.fly = True
#
#     def fly_phrase(self):
#         return "fly in the True_phrase" if self.fly else "fly in the False_phrase"
#
#
# class EarthHero(SuperHero):
#     def __init__(self, name, nickname, superpower, health_points, catchphrase, damage=0, fly=False):
#         super().__init__(name, nickname, superpower, health_points, catchphrase)
#         self.damage = damage
#         self.fly = fly
#
#     def double_health(self):
#         super().double_health()
#         self.fly = True
#
#     def fly_phrase(self):
#         return "fly in the True_phrase" if self.fly else "fly in the False_phrase"
#
#
# class Villain(SuperHero):
#     air_property = "Evil Wings"
#
#     def __init__(self, name, nickname, superpower, health_points, catchphrase, damage=0, fly=False):
#         super().__init__(name, nickname, superpower, health_points, catchphrase)
#         self.damage = damage
#         self.fly = fly
#
#     def gen_x(self, hero):
#         if isinstance(hero, SuperHero):
#             hero.health_points -= self.damage
#             return hero.health_points
#         return "Invalid hero"
#
#     def crit(self, value):
#         return value ** self.damage
#
#
# hero = SuperHero("Кларк Кент", "Superman",
#                      "Ал абада жана космосто учкан супер күчкө ээ, көпчүлүк зыянга туруштук бере алат,\n "
#                      "Көздөрүнөн ысык жарык агып турат, ал рентгендик көрүнүшкө ээ жана жакын жана алыстан көрө алат,\n"
#                      "супер тездик жана мыкты угуусу бар.", 2000, "Superman")
#
# boy = Superboy("Кон-Эл", "Superboy",
#                 "Супербoй: абада учууга тоскоол болгон супер Күчтөрүнүн аркасында абдан алыска секирет.\n "
#                 "Суперменге караганда алсызыраак, бою кыска, зыянга учурашы мүмкүн бирок жакшы бойдон кала берет,\n"
#                 "көңүл бурбаңыз анын көздөрү жылуу көк жарык нур чачат анткени ал тез-тез ачууланат, рентген нурлары бар, \n"
#                 "ал жакын жана алыстан көрө "
#                 "алат"
#                 "ал.\n Суперменге караганда ылдамыраак кыймылдайт жана угуусу абдан күчтүү. .",
#                 1300, "Superboy")
#
# air_hero = AirHero("Ang", "Avatar", "air control has the power", 1000, "airHero", damage=40)
# earth_hero = EarthHero("Тоф Бейфонг", "Тоф Бейфонг", "stone and soil have the ability to control",
#                        1000, "earthHero", damage=40)
#
# villain = Villain("Titan", "Titan", "Evil powers", 400, "Fear me!", damage=30)
#
# print(hero.print_name())
# hero.double_health()
# print(f"Удвоенное здоровье:{hero.health_points}")
# print(f"Длина ключевой фразы: {len(hero)}")
# print(hero)
#
# print(boy.print_name())
# boy.double_health()
# print(f"Удвоенное здоровье: {boy.health_points}")
# print(f"Длина ключевой фразы: {len(boy)}")
# print(boy)
#
# print(air_hero.print_name())
# air_hero.double_health()
# print(f"AirHero health: {air_hero.health_points}")
# print(air_hero.fly_phrase())
# print(air_hero)
#
# print(earth_hero.print_name())
# earth_hero.double_health()
# print(f"EarthHero health: {earth_hero.health_points}")
# print(earth_hero.fly_phrase())
# print(earth_hero)
#
# print(villain.print_name())
# print(f"Villain's adjusted health: {villain.gen_x(air_hero)}")
# print(f"Crit damage: {villain.crit(100)}")
# print(villain)
# ###############################################################################################################
# class Bank:
#     def __init__(self, name, balance):
#         self._name = name
#         self._balance = balance
#
#     def moneyX(self):
#         while True:
#             card = int(input("1) Узнать ваш баланс\n2)Пополнить баланс "))
#             if card == 1:
#                 print(f"Ваш баланс {self._balance}")
#                 break
#             elif card == 2:
#                 top_up = int(input("Сколько хотите добавить? "))
#                 print(f"Теперь ваш баланс составляет {self._balance + int(top_up)}")
#                 break
#             else:
#                 print("Введите правильный номер!!!")
#
#     def _kill(self):
#         print("Ваш счет обнуляется...")
#         self._balance = self._balance - self._balance
#         return self._balance
#
#     def __jackpot(self):
#         self._balance *= 10
#         print(f"Баланс после джекпота {self._balance}")
#
#     @property
#     def jackpot(self):
#         return self.__jackpot
#
#     def copy(self, other):
#         if isinstance(other, Bank):
#             self._balance += other._balance
#             print(f"Ваш баланс объединен. Новый баланс {self._balance}")
#         else:
#             print("Можно объединить только с объектом класса Bank")
#
#     def __str__(self):
#         return f"Name {self._name}, balance {self._balance}"
# #
# #
# #
# account1 = Bank("Bektur", 2000)
# account2 = Bank("Baiel", 1000)
# # account2.moneyX()
# # print(account1._kill())
# # print(dir(Bank))
# # account1._Bank__jackpot()
# # account1.copy(account2)
# # account1._kill()
# # print(account1.__str__())
# # print(account2.__str__())
#
# from abc import ABC, abstractmethod
#
#
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
#
#     @abstractmethod
#     def perimeter(self):
#         pass
#
#
# class Rectangle(Shape):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#
#     def area(self):
#         return self.width * self.height
#
#     def perimeter(self):
#         return 2 * (self.width + self.height)
#
#
# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius
#
#     def area(self):
#         return 3.14 * self.radius ** 2
#
#     def perimeter(self):
#         return 2 * 3.14 * self.radius
#
##
# прямоугольник = Rectangle(6, 8)
# тоголок = Circle(7)
#
# print(прямоугольник.area())
# print(прямоугольник.perimeter())
# print(тоголок.area())
# print(тоголок.perimeter())
#

#
# class Car:
#     def __init__(self, model, size):
#         self.model = model
#         self.size = size
#
#     def __car(self):
#
#########################################


# alfabet = ('a','e','i','o','u','y')
# while True:
#     word = input('сөз жаз: ').lower()
#     a = 0
#     b = 0
#     for i in word:
#         if i in alfabet:
#             a += 1
#         else:
#             b += 1
#
#     print( f'согласный: {a}, '
#            f'гласный: {b}')
# # # # # #
# word = input('сөз жаз: ')
#
# print(word.upper())
# print(len(word))
# print(word.count('а'))
# print(word.replace('а', 'о'))
# print(word.split())
# # print(word.join())
# print(word.lower())
# print(word.title())
# # # # # # # # #
# x = (1, 2, 3)
# x.add(2)
# print(len(x))
# # # # # 3
# a = {'x': 1, 'y': 2}
# for k, v in a.items():
#     print(k, v*2)
# # # # # # # # #
# def count_letters(text):
#
#     alfabet = ('a','e','i','o','u','y')
#     a = 0
#     b = 0
#     for i in text:
#         if i.isalpha():
#             if i in alfabet:
#                 a += 1
#             else:
#                 b += 1
#     return {f'гласный': a, 'согласный': b}
# print(count_letters("Hello World"))
# def split_even_odd(nums):
#
#     even = []
#     odd = []
#
#     for i in nums:
#         if i % 2 == 0:
#             even.append(i)
#         else:
#             odd.append(i)
#     return [even, odd]
# print(split_even_odd([1, 2, 3, 4, 5]))
# # Ожидаемый вывод / Чыгышы:
# # [2, 4]
# # [1, 3, 5]
#
# def word_count(text):
#
#     total_words = 0
#     unique_words = 0
#     text_lower = text.lower()
#     text_split = text_lower.split()
#     total_words += len(text_split)
#     unique_words += len(set(text_split))
#
#     return {f'total_words ': total_words, 'unique_words ': unique_words}
#
# print(word_count("hello world hello"))
#
#
#
#
#
# def number_change():
#     n = int( input().lstrip() )
#     if n % 2 != 0:
#         print( "Weird" )
#
#     elif n % 2 == 0:
#
#         if 2 <= n <= 5:
#             print( "Not Weird" )
#
#         elif 6 <= n <= 20:
#             print( "Weird" )
#
#         elif n > 20:
#             print( "Not WeiGIT rd" )
#
# print(number_change())


# def count_letters(text):
#
# print(count_letters("Hello World"))
# # {'гласных': 3, 'согласных': 7}
#


# def most_common_word(text):
#     if len(text):
#         print()
#     return

# print(most_common_word('hi hi hi hello hi hello'))


# x = None
# print(x is None)

# def salam():
#     print("Салам!")
#     # бул жерде return жок
#
# jiynyk = salam()
# print(jiynyk)

# for i in range(5, 0, -1):
#     print(i)
#
# def tuple_frequencies(t):
#     frequencies = {}
#     for i in t:
#         if i in frequencies:
#             frequencies[i] += 1
#         else:
#             frequencies[i] = 1
#     return frequencies
#
# print(tuple_frequencies((1, 2, 3, 5, 1, 8, 0)))

# def move_zeroes(nums):
#     # Нөл эмес сандарды жайгаштыруу үчүн позиция
#     non_zero_pos = 0
#
#     # Тизмени аралап чыгабыз
#     for i in range( len( nums ) ):
#         # Эгер учурдагы сан нөл эмес болсо
#         if nums[i] != 0:
#             # Аны non_zero_pos позициясына жылдырабыз
#             nums[non_zero_pos], nums[i] = nums[i], nums[non_zero_pos]
#             non_zero_pos += 1
#
#
# # Мисал:
# arr = [0, 1, 0, 3, 12]
# move_zeroes( arr )
# print( arr )
# Натыйжа: [1, 3, 12, 0, 0]