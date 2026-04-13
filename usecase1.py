class Vehicle:
    def __init__(self, vehicle_id, model, battery_percentage):
        self.vehicle_id = vehicle_id
        self.model = model
        self.battery_percentage = battery_percentage

    def display(self):
        print(f"ID: {self.vehicle_id}, Model: {self.model}, Battery: {self.battery_percentage}%")

if __name__ == "__main__":
    v1 = Vehicle("V1", "Mercedes EQC 300", 90)
    v2 = Vehicle("V2", "BYD Seal", 78)
        
    v1.display()
    v2.display()