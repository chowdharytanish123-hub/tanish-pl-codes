# Parent class
class vehicle :
  def move(self):
    print("The vehicle is moving")
# Subclass 1
class Car(vehicle):
  def move(self) :
    print("Driving on the road") 
# Subclass 2
class Bicycle(vehicle):
  def move(self):
    print("Pedaling on the road") 
# Demonstrate polymorphism
vehicles = [Car(), Bicycle()] 
for v in vehicles:
  v.move()