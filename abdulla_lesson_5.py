class Bank:
    def __init__(self, name, id, balance=0):
        self.name = name
        self.__id = id
        self.__balance = balance

    def print_name(self):
        return f" Атыңыз: {self.name} id {self.__id}"

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Эсебиңизге {amount} сом кошулду. Сизде балансыңыз {self.__balance} сом.")
        else:
            print("Акча положениеси туура эмес. Оң сумма киргизиңиз.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"Эсебиңизден {amount} сом алынды. Сизде балансыңыз {self.__balance} сом.")
        else:
            print("Баланс жетишсиз же туура эмес сумма.")

    def __jackpot(self):
        self.__balance *= 10
        print(f"Баланс 10 эсе көбөйтүлдү. Жаңы баланс: {self.__balance} сом.")

    def __kill(self):
        self.__balance = 0
        print(f"Эсебиңиз нөлгө теңелди.")

    def merge_balance(self, other):
        if isinstance(other, Bank):
            self.__balance += other.__balance
            other.__balance = 0
            print(f"Баланс бириктирилди. Жаңы баланс: {self.__balance} сом.")
        else:
            print("Мурда белгиленген объекти Bank классынын объектиси болуусу керек.")

    def status(self):
        print(f"Кардардын аты: {self.name}")
        print(f"Баланс: {self.__balance} сом")

account1 = Bank("Erjan", 1, 100)
account2 = Bank("Daniel", 2, 150)
account1.deposit(50)
account1.withdraw(30)
account1.merge_balance(account2)
account1.status()
account2.status()