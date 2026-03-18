class Classlaptop:
    def __init__(self, laptop_name, ram):
        self.laptop_name = laptop_name
        self.ram = ram
    def run(self): 
           
        print(f"{self.laptop_name} is running well")

laptop1 = Classlaptop("lenovo", "4 Gb")
laptop1.run()