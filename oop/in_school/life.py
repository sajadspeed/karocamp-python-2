class Person:
    def __init__(self, name, age, gender, energy=100, iq=50, eq=50):
        self.name = name
        self.age = age
        self.gender = gender  # True => lady, False => Male
        self.energy = energy
        self.iq = iq  # IQ is about logic
        self.eq = eq  # EQ is about how to feel

    def say_my_name(self):
        print(f"*** {self.name} ***")

    def birthday(self):
        self.age += 1

    def learn(self, iq, eq):
        self.iq += iq
        self.eq += eq
        print(f"Learn more | IQ: {self.iq}, EQ: {self.eq}")

    def is_grownup_in_iq(self):  # Mentally
        return self.iq >= 90

    def is_grownup_in_eq(self):  # Mentally
        return self.eq >= 90


class Programmer(Person):
    def __init__(self, name, age, gender, company_name, energy=100, iq=50, eq=50):
        super().__init__(name, age, gender, energy, iq, eq)
        self.company_name = company_name

    def learn(self):
        super().learn(20, 5)

    def coding(self):
        if self.is_grownup_in_iq():
            print("I'm coding... Don't bother me. Go away. Go to hell.")
        else:
            print("🍌")


class Dancer(Person):
    def __init__(self, name, age, gender, group_name, energy=100, iq=50, eq=50):
        super().__init__(name, age, gender, energy, iq, eq)
        self.group_name = group_name

    def learn(self):
        super().learn(iq=5, eq=20)

    def dancing(self):
        if self.is_grownup_in_eq():
            if self.gender is None:
                print("🩰")
            elif self.gender:
                print("💃💃💃💃💃")
            else:
                print("🕺🕺🕺🕺🕺")
        else:
            print("Go away baby.")


class Singer(Person):
    def __init__(self, name, age, gender, band_name, energy=100, iq=50, eq=50):
        super().__init__(name, age, gender, energy, iq, eq)
        self.band_name = band_name

    def learn(self):
        super().learn(iq=6, eq=20)

    def sing(self):
        if self.is_grownup_in_eq():
            print("🎤🎤🎤")
        else:
            print("....")

    def play_guitar(self):
        if self.is_grownup_in_eq():
            print("🎸🎸🎸🎸")
        else:
            print("....")


illia = Programmer("Illia", 24, False)
illia.company_name = "Pana"

# Eating
illia.learn()
illia.learn()

illia.coding()
