# This is our base class called Superhero
class Superhero:
    # Constructor: used to initialize the object with unique values
    def __init__(self, name, power, level):
        self.name = name          # Superhero's name
        self.power = power        # Superhero's special power
        self.level = level        # Superhero's strength level

    # Method to introduce the superhero
    def introduce(self):
        print(f"Hi, I'm {self.name} and my power is {self.power}!")

    # Method to simulate a fight
    def fight(self):
        print(f"{self.name} is fighting with power level {self.level}!")

# Now we create a subclass called FlyingHero that inherits from Superhero
class FlyingHero(Superhero):
    # Constructor: we add a new attribute 'flight_speed'
    def __init__(self, name, power, level, flight_speed):
        # Call the parent class constructor to set name, power, and level
        super().__init__(name, power, level)
        self.flight_speed = flight_speed  # New attribute specific to FlyingHero

    # Overriding the fight method to show polymorphism
    def fight(self):
        print(f"{self.name} is flying at {self.flight_speed} km/h and fighting!")

# Let's create objects from both classes
hero1 = Superhero("BoltMan", "Electric Shock", 80)
hero2 = FlyingHero("SkyQueen", "Wind Blast", 90, 300)

# Call their methods
hero1.introduce()
hero1.fight()

hero2.introduce()
hero2.fight()

# Base class Vehicle
class Vehicle:
    def move(self):
        print("This vehicle is moving.")

# Subclass Car
class Car(Vehicle):
    def move(self):
        print("Driving on the road ")

# Subclass Plane
class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ")

# Subclass Boat
class Boat(Vehicle):
    def move(self):
        print("Sailing on water ")

# Create a list of different vehicles
vehicles = [Car(), Plane(), Boat()]

# Loop through each vehicle and call its move method
for v in vehicles:
    v.move()