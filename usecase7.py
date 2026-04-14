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
            print("Invalid battery value")

    def get_maintenance_status(self):
        return self.__maintenance_status

    def set_maintenance_status(self, status):
        self.__maintenance_status = status

    def display(self):
        print("ID:", self.vehicle_id, "| Model:", self.model, "| Battery:", self._battery_percentage)

    def __eq__(self, other):
        return self.vehicle_id == other.vehicle_id

    @abstractmethod
    def calculate_trip_cost(self, value):
        pass


class ElectricCar(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage, seating_capacity):
        super().__init__(vehicle_id, model, battery_percentage)
        self.seating_capacity = seating_capacity

    def calculate_trip_cost(self, distance):
        return 5 + (0.5 * distance)


class ElectricScooter(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage, max_speed):
        super().__init__(vehicle_id, model, battery_percentage)
        self.max_speed = max_speed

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

        vehicles = self.hubs[hub_name]

        for v in vehicles:
            if v == vehicle:
                print("Duplicate vehicle ID not allowed")
                return

        vehicles.append(vehicle)
        print("Vehicle added to", hub_name)

    def display_hubs(self):
        for hub in self.hubs:
            print("\nHub:", hub)

            vehicles = self.hubs[hub]

            for v in vehicles:
                print("Vehicle ID:", v.vehicle_id, "| Model:", v.model)


if __name__ == "__main__":
    print("UC7 Demo - Duplicate Check")

    manager = FleetManager()

    manager.add_hub("Downtown")

    car1 = ElectricCar("C1", "Tesla", 90, 5)
    car2 = ElectricCar("C1", "Tesla X", 80, 5)  

    manager.add_vehicle("Downtown", car1)
    manager.add_vehicle("Downtown", car2)

    manager.display_hubs()