class Person:
    name = "Gomnam"
    age = 0

    def say_my_name(self):
        print(f"*** {self.name} ***")

    def birthday(self):
        self.age += 1


illia = Person()
illia.name = "Illia"
illia.age = 32

aria = Person()
aria.name = "Aria"

krsh = Person()
krsh.name = "Kiarash"


illia.say_my_name()
illia.birthday()
print(illia.age)
