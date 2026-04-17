import json
import csv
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
    
    def __str__(self):
        return f"ID: {self.vehicle_id} | Model: {self.model} | Battery: {self._battery_percentage}"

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
            for v in self.hubs[hub]:
                v.display()

    #search by hub
    def search_by_hub(self, hub_name):
        if hub_name in self.hubs:
            return self.hubs[hub_name]
        return []

    #battery search
    def search_by_battery(self, min_battery):
        result = []

        for vehicles in self.hubs.values():   # list of vehicles per hub
            for v in vehicles:               # each vehicle
                if v.get_battery() > min_battery:
                    result.append(v)

        return result
    
    #battery search using lambda
    def search_by_battery_lambda(self, min_battery):
        all_vehicles = []

        for vehicles in self.hubs.values():
            all_vehicles.extend(vehicles)

        return list(filter(lambda v: v.get_battery() > min_battery, all_vehicles))
    
    def categorized_view(self):
        categorized = {
            "Car": [],
            "Scooter": []
        }

        for vehicles in self.hubs.values():
            for v in vehicles:
                if isinstance(v, ElectricCar):
                    categorized["Car"].append(v)
                elif isinstance(v, ElectricScooter):
                    categorized["Scooter"].append(v)

        return categorized
    
    def fleet_analytics(self):
        status_count = {
            "Available": 0,
            "On Trip": 0,
            "Under Maintenance": 0
        }

        for vehicles in self.hubs.values():
            for v in vehicles:
                status = v.get_maintenance_status()

                if status in status_count:
                    status_count[status] += 1

        return status_count
    
    def sort_vehicles_by_model(self, hub_name):
        if hub_name not in self.hubs:
            print("Hub does not exist")
            return []

        vehicles = self.hubs[hub_name]

        return sorted(vehicles, key=lambda v: v.model)

    def sort_by_battery(self, hub_name):
        if hub_name not in self.hubs:
            print("Hub does not exist")
            return []

        vehicles = self.hubs[hub_name]

        return sorted(vehicles, key=lambda v: v.get_battery(), reverse=True)
        
    def sort_by_fare(self, hub_name):
        if hub_name not in self.hubs:
            print("Hub does not exist")
            return []

        vehicles = self.hubs[hub_name]

        return sorted(vehicles, key=lambda v: v.calculate_trip_cost(10), reverse=True)
    

    def save_to_csv(self, filename):
        with open(filename, mode='w', newline='') as file:
            writer = csv.writer(file)

            
            writer.writerow(["Hub", "VehicleID", "Model", "Battery", "Type"])

            for hub_name, vehicles in self.hubs.items():
                for v in vehicles:
                    vehicle_type = type(v).__name__

                    writer.writerow([
                        hub_name,
                        v.vehicle_id,
                        v.model,
                        v.get_battery(),
                        vehicle_type
                    ])

        print("Data saved to CSV")

    def load_from_csv(self, filename):

        with open(filename, mode='r') as file:
            reader = csv.DictReader(file)

            for row in reader:
                hub = row["Hub"]
                vehicle_id = row["VehicleID"]
                model = row["Model"]
                battery = int(row["Battery"])
                v_type = row["Type"]

                # recreate object
                if v_type == "ElectricCar":
                    vehicle = ElectricCar(vehicle_id, model, battery, 4)
                else:
                    vehicle = ElectricScooter(vehicle_id, model, battery, 60)

                # add hub if not exists
                if hub not in self.hubs:
                    self.add_hub(hub)

                self.add_vehicle(hub, vehicle)

        print("Data loaded from CSV")

    def save_to_json(self, filename):
        data = {}

        for hub_name, vehicles in self.hubs.items():
            data[hub_name] = []

            for v in vehicles:
                vehicle_data = {
                    "id": v.vehicle_id,
                    "model": v.model,
                    "battery": v.get_battery(),
                    "type": type(v).__name__
                }

                data[hub_name].append(vehicle_data)

        with open(filename, 'w') as file:
            json.dump(data, file, indent=4)

        print("Data saved to JSON")

    def load_from_json(self, filename):

        with open(filename, 'r') as file:
            data = json.load(file)

        for hub_name, vehicles in data.items():
            if hub_name not in self.hubs:
                self.add_hub(hub_name)

            for v in vehicles:
                vehicle_id = v["id"]
                model = v["model"]
                battery = v["battery"]
                v_type = v["type"]

                if v_type == "ElectricCar":
                    vehicle = ElectricCar(vehicle_id, model, battery, 4)
                else:
                    vehicle = ElectricScooter(vehicle_id, model, battery, 60)

                self.add_vehicle(hub_name, vehicle)

        print("Data loaded from JSON")


if __name__ == "__main__":

    manager = FleetManager()

    manager.add_hub("Downtown")
    manager.add_hub("Airport")

    car1 = ElectricCar("C1", "Tesla", 90, 5)
    car2 = ElectricCar("C2", "Tesla X", 70, 5)
    scoot1 = ElectricScooter("S1", "Ola", 85, 60)

    manager.add_vehicle("Downtown", car1)
    manager.add_vehicle("Downtown", scoot1)
    manager.add_vehicle("Airport", car2)

    print("\n--- Search by Hub ---")
    for v in manager.search_by_hub("Downtown"):
        v.display()

    print("\n--- Battery > 80  ---")
    for v in manager.search_by_battery(80):
        v.display()

    print("\n--- Battery > 80  ---")
    for v in manager.search_by_battery_lambda(80):
        v.display()

    result = manager.categorized_view()

    print("\nCars:")
    for v in result["Car"]:
        v.display()

    print("\nScooters:")
    for v in result["Scooter"]:
        v.display()

    car1.set_maintenance_status("On Trip")
    car2.set_maintenance_status("Under Maintenance")

    result = manager.fleet_analytics()

    for status, count in result.items():
        print(status + ":", count)

    sorted_list = manager.sort_vehicles_by_model("Downtown")

    for v in sorted_list:
        print(v)

    print("\n--- Sort by Battery ---")
    for v in manager.sort_by_battery("Downtown"):
        print(v)

    print("\n--- Sort by Fare ---")
    for v in manager.sort_by_fare("Downtown"):
        print(v)

    manager.save_to_csv("fleet.csv")
    manager.load_from_csv("fleet.csv")

    manager.save_to_json("fleet.json")
    manager.hubs = {}
    manager.load_from_json("fleet.json")