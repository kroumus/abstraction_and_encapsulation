from car import Car

def main():
    my_car = Car(2026, "Honda Civic")

    print("Accelerating")
    for i in range(1, 6):
        my_car.accelerate()
        print(f"Acceleration {i}: Current speed is {my_car.get_speed()} km/h")

    print("\n Breaking")
    for i in range(1,6):
        my_car.brake()
        print(f"Brake {i}: Current speed is {my_car.get_speed()} km/h")

if __name__ == "__main__":
    main()
