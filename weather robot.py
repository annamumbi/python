class WeatherRobot:
    def __init__(self, name):
        self.name = name
    
    def perform_tasks(self, weather, tasks):
        print("\n", self.name, "detected weather:", weather)
        for task in tasks[weather]:
            print("Performing:", task)

def predict_weather(temp, hum):
    if temp > 30 and hum > 60:
        return "Hot and Humid"
    elif temp < 20:
        return "Cold"
    else:
        return "Normal"

temperature = int(input("enter temperature in (c):"))
humidity = int(input("enter humidity in (%):"))

print("Temperature:", temperature)
print("Humidity:", humidity)
weather = predict_weather(temperature, humidity)
print("Weather:", weather)

robot_tasks = {
    "Hot and Humid": ["Activate Cooling System", "Stay Indoors"],
    "Cold": ["Activate Heater", "Move Slowly"],
    "Normal": ["Patrol Area", "Collect Data"]
}

robot = WeatherRobot("AI-Robo")
robot.perform_tasks(weather, robot_tasks)
