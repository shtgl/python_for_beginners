##### Multiple inheritance #####
class Preditor:
  def hunts(self):
    print("This animal hunts")

class Prey:
  def flees(self):
    print("This animal flees")

class Tiger(Preditor):
  pass

class Rabbit(Prey):
  pass

tiger = Preditor()
tiger.hunts()

##### Multilevel inheritance #####
class Animal:
  def __init__(self, name):
    self.name = name

class Preditor(Animal):
  def hunts(self):
    print(f"{self.name} hunts")

class Prey(Animal):
  def flees(self):
    print("This animal flees")

class Tiger(Preditor):
  pass

class Rabbit(Prey):
  pass

tiger = Preditor("Tiger")
tiger.hunts()

##### Super #####
class Animal:
  def __init__(self, name, eat):
    self.name = name 
    self.eat = eat
  
  def eats(self, name, eat):
    print(f"{self.name} eats {self.eat}")
  
class Dog(Animal):
  def __init__(self, name, eat):
    super().__init__(name, eat)
    super().eats(name, eat)
  
Dog("Bruno", "Chicken")
