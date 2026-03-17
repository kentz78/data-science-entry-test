class Car:
    """
    Task 1
    - Define a class named Car with attributes: make, model, year
    - Initialize these attributes in the __init__ method
    - Add a method named describe_car() that prints information about the car as "Year Make Model"
    """

class Car:
    def __init__(self, make: str, model: str, year: int):       #Initialize a Car instance with make, model, and year
        self.make = make
        self.model = model
        self.year = year
    
    def describe_car(self) -> None:                             #Print car information in "Make: xxx, Model: xxx, Year: xxx" format
        print(f"Make:{self.make}, Model:{self.model}, Year: {self.year}")
        
        
        
# Task 2
# Create an instance of the Car class with the following attributes and call describe_car method:
# - Make: Toyota, Model: Corolla, Year: 2020



car1 = Car("Toyota", "Corolla", 2020)
car1.describe_car()                     #Make:Toyota, Model:Corolla, Year: 2020


# extra test

car2 = Car("Toyota", "Camry", 2023) 
car2.describe_car()                     #Make:Toyota, Model:Camry, Year: 2023

car3 = Car("Tesla", "Model3", 2025) 
car3.describe_car()                     #Make:Tesla, Model:Model3, Year: 2025

