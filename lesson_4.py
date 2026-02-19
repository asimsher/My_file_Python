class SuperHero:
    def __init__(self, name, nickname, superpower, health_points, catchphrase):
        self.name = name
        self.nickname = nickname
        self.superpower = superpower
        self.health_points = health_points
        self.catchphrase = catchphrase

    def print_name(self):
        return f"name:  {self.name}"

    def double_health(self):
        self.health_points *= 2

    def __str__(self):
        return (f"Nickname: {self.nickname},\n"
                f"Superpower: {self.superpower},\n")

    def __len__(self):
        return len(self.catchphrase)


class Superboy(SuperHero):
    def __init__(self, name, nickname, superpower, health_points, catchphrase):
        super().__init__(name, nickname, superpower, health_points, catchphrase)




class AirHero(SuperHero):
    air_property = "Wings"

    def __init__(self, name, nickname, superpower, health_points, catchphrase, damage=0, fly=False):
        super().__init__(name, nickname, superpower, health_points, catchphrase)
        self.damage = damage
        self.fly = fly

    def double_health(self):
        super().double_health()
        self.fly = True

    def fly_phrase(self):
        return "fly in the True_phrase" if self.fly else "fly in the False_phrase"


class EarthHero(SuperHero):
    def __init__(self, name, nickname, superpower, health_points, catchphrase, damage=0, fly=False):
        super().__init__(name, nickname, superpower, health_points, catchphrase)
        self.damage = damage
        self.fly = fly

    def double_health(self):
        super().double_health()
        self.fly = True

    def fly_phrase(self):
        return "fly in the True_phrase" if self.fly else "fly in the False_phrase"


class Villain(SuperHero):
    air_property = "Evil Wings"

    def __init__(self, name, nickname, superpower, health_points, catchphrase, damage=0, fly=False):
        super().__init__(name, nickname, superpower, health_points, catchphrase)
        self.damage = damage
        self.fly = fly

    def gen_x(self, hero):
        if isinstance(hero, SuperHero):
            hero.health_points -= self.damage
            return hero.health_points
        return "Invalid hero"

    def crit(self, value):
        return value ** self.damage


hero = SuperHero("Кларк Кент", "Superman",
                     "Ал абада жана космосто учкан супер күчкө ээ, көпчүлүк зыянга туруштук бере алат,\n "
                     "Көздөрүнөн ысык жарык агып турат, ал рентгендик көрүнүшкө ээ жана жакын жана алыстан көрө алат,\n"
                     "супер тездик жана мыкты угуусу бар.", 2000, "Superman")

boy = Superboy("Кон-Эл", "Superboy",
                "Супербoй: абада учууга тоскоол болгон супер Күчтөрүнүн аркасында абдан алыска секирет.\n "
                "Суперменге караганда алсызыраак, бою кыска, зыянга учурашы мүмкүн бирок жакшы бойдон кала берет,\n"
                "көңүл бурбаңыз анын көздөрү жылуу көк жарык нур чачат анткени ал тез-тез ачууланат, рентген нурлары бар, \n"
                "ал жакын жана алыстан көрө "
                "алат\n"
                "ал. Суперменге караганда ылдамыраак кыймылдайт жана угуусу абдан күчтүү. .",
                1300, "Superboy")

air_hero = AirHero("Ang", "Avatar", "air control has the power", 1000, "airHero", damage=40)
earth_hero = EarthHero("Тоф Бейфонг", "Тоф Бейфонг", "stone and soil have the ability to control",
                       1000, "earthHero", damage=40)

villain = Villain("Titan", "Titan", "Evil powers", 400, "Fear me!", damage=30)

print(hero.print_name())
hero.double_health()
print(f"Удвоенное здоровье:{hero.health_points}")
print(f"Длина ключевой фразы: {len(hero)}")
print(hero)

print(boy.print_name())
boy.double_health()
print(f"Удвоенное здоровье: {boy.health_points}")
print(f"Длина ключевой фразы: {len(boy)}")
print(boy)

print(air_hero.print_name())
air_hero.double_health()
print(f"AirHero health: {air_hero.health_points}")
print(air_hero.fly_phrase())
print(air_hero)

print(earth_hero.print_name())
earth_hero.double_health()
print(f"EarthHero health: {earth_hero.health_points}")
print(earth_hero.fly_phrase())
print(earth_hero)

print(villain.print_name())
print(f"Villain's adjusted health: {villain.gen_x(air_hero)}")
print(f"Crit damage: {villain.crit(10)}")
print(villain)
