#Activity 1: Object Oriented Programming demonstrating attributes, mehods, and encapsulation.
class Book:
    def __init__(self, title, author, authorAge):
        self.title = title
        self.author = author
        self._authorAge = authorAge
    def drive(self):
        print(f"{self.title} is authored by {self.author}")
my_car = Book('The road to ruin', 'James Rickards', 62)

my_car.drive()

#Activity 2: Polymorphism
class Vehicle:
  def move(self):
    print('This animal makes a sound.')

class Car(Vehicle):
  def move(self):
    print('Road')

class Airplane(Vehicle):
  def move(self):
    print('Air')

class Yatch(Vehicle):
  def move(self):
    print('Sea')

for item in [Car(), Airplane(), Yatch()]:
 item.move()
