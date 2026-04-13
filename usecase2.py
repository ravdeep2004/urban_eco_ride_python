class Vehicle:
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


    def get_rental_price(self):
        return self.__rental_price
    
    def set_rental_price(self, price):
        if price >= 0:
            self.__rental_price = price
        else:
            print("Price cannot be negative")


    def display(self):
        print(f"ID: {self.vehicle_id}, Model: {self.model}, Battery: {self._battery_percentage}%")

if __name__ == "__main__":
    v1 = Vehicle("V1", "Tesla", 90)

    v1.display()

    v1.set_battery(120)   
    v1.set_battery(80)   

    print("Battery:", v1.get_battery())

    v1.set_rental_price(500)
    print("Price:", v1.get_rental_price())