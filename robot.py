class Robot:
    def __init__(self, name, model):
        self.name = name
        self.model = model
        self.battery = 100

    def move_forward(self, steps):
        print(f"{self.name} moves forward {steps} steps.")
        self.battery -= steps * 0.5

    def check_battery(self):
        print(f"{self.name}'s battery is at {self.battery}%")

    def sense_temperature(self, temp):
        if temp > 30:
            print(f"{self.name}: Temperature is high! Taking precautions.")
        else:
            print(f"{self.name}: Temperature is normal.")