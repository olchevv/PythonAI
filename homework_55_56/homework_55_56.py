
class Pet:
    def __init__(self, name, satiety, energy):
        self.name = name
        self.satiety = satiety
        self.energy = energy
    def sleep(self):
        self.energy += self.satiety

        if self.energy > 100:
            self.energy = 100
    def eat(self, food_amount):
        if self.satiety + food_amount > 100:
            self.satiety = 100
        else:
            self.satiety += food_amount
    def play(self, activity_level):
        pass
    def make_sound(self):
        pass

class Cat(Pet):
    def play(self, activity_level):
        if self.satiety > 60:
            self.energy -= activity_level*2
            self.satiety -= activity_level

            if self.energy < 0:
                self.energy = 0
            if self.satiety < 0:
                self.satiety = 0
        else:
            print(f"{self.name} is too hungry and tired to play")
    def make_sound(self):
        print("Meow")

    #  catch_mouse() – якщо energy > 30, ловить мишу. Якщо
    # satiety > 40, то грається з мишею, інакше їсть
    def catch_mouse(self):
        if self.energy > 30:
           print(f"{self.name} caught a mouse")
           if self.satiety > 40:
               print(f"{self.name} plays with a mouse")
           elif self.satiety < 40:
               print(f"{self.name} eats a mouse")
        else:
            print(f"{self.name} is too tired to catch a mouse")
            self.eat(20)


#  play(activity_level) – якщо satiety > 15, зменшує energy на
# activity_level//2 та satiety на acticity_level//2
#  make_sound() – виводить ‘Гав’
#  fetch_ball() – ловить м’яча якщо satiety>10, зменшує
# energy на 5

class Dog(Pet):
    def play(self, activity_level):
        if self.satiety > 15:
            self.energy -= activity_level//2
            self.satiety -= activity_level//2

            if self.energy < 0:
               self.energy = 0
            if self.satiety < 0:
               self.satiety = 0
            print(f"{self.name} is playing")
        else:
            print(f"{self.name} is too hungry and tired to play")
            self.eat(20)

    def make_sound(self):
        print("Gav")

    def fetch_ball(self):
        if self.satiety > 10:
            print(f"{self.name} caught a ball")
            self.energy -= 5
            if self.energy < 0:
                self.energy = 0
        else:
            print(f"{self.name} is too hungry and tired to play")
            self.eat(20)

dog1 = Dog("kulka", 8, 7)
dog2 = Dog("burulka", 40, 51)

print(dog1.satiety)
dog1.play(5)
print(dog1.satiety)