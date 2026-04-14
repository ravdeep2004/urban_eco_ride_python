
from abc import ABC, abstractmethod


class Vehicle(ABC):  
    def __init__(self, vehicle_id, model, battery_percentage):
        self.vehicle_id = vehicle_id
        self.model = model
        self._battery_percentage = battery_percentage   
        self.__maintenance_status = "Available"          
        self.__rental_price = 0                          


    def get_battery(self):
        return self._battery_percentage

    def set_battery(self, value):
        if 0 <= value <= 100:
            self._battery_percentage = value
        else:
            print("Invalid battery value ")

    
    def get_maintenance_status(self):
        return self.__maintenance_status

    def set_maintenance_status(self, status):
        self.__maintenance_status = status

    
    def get_rental_price(self):
        return self.__rental_price

    def set_rental_price(self, price):
        if price >= 0:
            self.__rental_price = price
        else:
            print("Price cannot be negative")

    
    def display(self):
        print(f"ID: {self.vehicle_id}, Model: {self.model}, Battery: {self._battery_percentage}%")

   
    @abstractmethod
    def calculate_trip_cost(self, value):
        pass



class ElectricCar(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage, seating_capacity):
        super().__init__(vehicle_id, model, battery_percentage)
        self.seating_capacity = seating_capacity

    def display(self):
        super().display()
        print(f"Seating Capacity: {self.seating_capacity}")

    def calculate_trip_cost(self, distance):
        return 5 + (0.5 * distance)


class ElectricScooter(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage, max_speed):
        super().__init__(vehicle_id, model, battery_percentage)
        self.max_speed = max_speed

    def display(self):
        super().display()
        print(f"Max Speed: {self.max_speed} km/h")

    def calculate_trip_cost(self, minutes):
        return 1 + (0.15 * minutes)


class FleetManager:
    def __init__(self):
        self.hubs = {}   

    def add_hub(self, hub_name):
        if hub_name not in self.hubs:
            self.hubs[hub_name] = []
            print("Hub created:", hub_name)
        else:
            print("Hub already exists")

    def add_vehicle(self, hub_name, vehicle):
        if hub_name not in self.hubs:
            print("Hub does not exist")
            return

        self.hubs[hub_name].append(vehicle)
        print("Vehicle added to", hub_name)

    def display_hubs(self):
        for hub in self.hubs:
            print("\nHub:", hub)

            vehicles = self.hubs[hub]

            for v in vehicles:
                print("Vehicle ID:", v.vehicle_id, "| Model:", v.model)

if __name__ == "__main__":

    manager = FleetManager()

    manager.add_hub("Downtown")
    manager.add_hub("Airport")

    car = ElectricCar("C1", "Tesla", 90, 5)
    scooter = ElectricScooter("S1", "Ola", 80, 60)

    manager.add_vehicle("Downtown", car)
    manager.add_vehicle("Airport", scooter)

    manager.display_hubs()