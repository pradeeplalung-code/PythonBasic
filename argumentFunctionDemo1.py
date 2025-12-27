cars = [
    {"make":"ford", "model":"Fiesta", "mileage":23000, "fuel_consumed":460},
    {"make":"ford", "model":"Focus", "mileage":17000, "fuel_consumed":359},
    {"make":"BMW", "model":"X5", "mileage":17000, "fuel_consumed":800}
]

def calculate_mpg(car):
    mpg = car["mileage"]/car["fuel_consumed"]
    return mpg

def car_name(car):
    name = f"{car['make']} {car['model']}"
    return name

def print_car_info(car):
    j = calculate_mpg(car)
    i = car_name(car)
    print(f"{i} does {j} miles per gallon")

for car in cars:
    print_car_info(car)
