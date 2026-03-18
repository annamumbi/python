# Combined Python Program: AI Robotics with Classes and Objects

# Base Robot Class
class Robot:
    def __init__(self, name, model):
        self.name = name
        self.model = model
        self._battery = 100  # Encapsulated attribute

    def move_forward(self, steps):
        print(f"{self.name} moves forward {steps} steps.")
        self._battery -= steps * 0.5

    def check_battery(self):
        print(f"{self.name}'s battery: {self._battery}%")

    def sense_temperature(self, temp):
        if temp > 30:
            print(f"{self.name}: Temperature is high! Taking precautions.")
        else:
            print(f"{self.name}: Temperature is normal.")

    # Encapsulation method to safely use battery
    def use_battery(self, amount):
        self._battery -= amount

# Inheritance: FlyingRobot inherits from Robot
class FlyingRobot(Robot):
    def fly(self, meters):
        print(f"{self.name} flies {meters} meters.")
        self.use_battery(meters * 0.8)

# Polymorphism: Different robots perform tasks differently
class CleaningRobot(Robot):
    def perform_task(self):
        print(f"{self.name} is cleaning the floor.")

class SecurityRobot(Robot):
    def perform_task(self):
        print(f"{self.name} is patrolling the area.")

# Create objects
robot1 = Robot("AI-Rover", "Model-X")
drone = FlyingRobot("SkyBot", "Model-F")
cleaner = CleaningRobot("CleanBot", "Model-C")
security = SecurityRobot("GuardBot", "Model-S")

# Use attributes and methods
robot1.move_forward(10)
drone.fly(50)
robot1.sense_temperature(32)
drone.check_battery()

# Demonstrate polymorphism
robots = [cleaner, security]
for r in robots:
    r.perform_task()

# Encapsulation: Access battery safely
print(f"{robot1.name}'s battery after movement: {robot1._battery}% (accessed directly for demonstration)")
