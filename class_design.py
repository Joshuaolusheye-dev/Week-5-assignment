# Parent Class
class Character:
    def _init_(self, name, origin):
        self.name = name
        self.origin = origin

    def info(self):
        return f"{self.name} from {self.origin}"

# Child Class (Inheritance)
class Superhero(Character):
    def _init_(self, name, origin, power, weakness):
        super()._init_(name, origin)
        self.power = power
        self.weakness = weakness
        self.energy = 100

    def use_power(self, amount):
        if self.energy - amount >= 0:
            self.energy -= amount
            print(f"{self.name} uses {self.power}! 💥 Energy left: {self.energy}%")
        else:
            print(f"{self.name} is too weak... needs rest 💤")

    def recharge(self):
        self.energy = 100
        print(f"{self.name} is recharged and ready to fight! ⚡")

# Example
hero1 = Superhero("Shadowstrike", "Earth", "Invisibility", "Sunlight")
print(hero1.info())
hero1.use_power(40)
hero1.recharge()


# Base class
class Animal:
    def move(self):
        print("This animal moves somehow 🐾")

# Subclasses overriding move()
class Dog(Animal):
    def move(self):
        print("The dog runs on four legs 🐕")

class Bird(Animal):
    def move(self):
        print("The bird flies through the sky 🦅")

class Snake(Animal):
    def move(self):
        print("The snake slithers silently 🐍")

# Polymorphism in action
animals = [Dog(), Bird(), Snake()]

for a in animals:
    a.move()