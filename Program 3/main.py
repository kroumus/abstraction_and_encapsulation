from pet import Pet

def main():
    my_pet = Pet()

    print("Enter your pet information:")
    name_input = input("Enter your pet's name: ")
    type_input = input("Enter the type of animal: ")
    while True:
        try:
            age_input = int(input("Enter your pet's age: "))
            break
        except ValueError:
            print("Please enter a number for age")
    
    my_pet.set_name(name_input)
    my_pet.set_animal_type(type_input)
    my_pet.set_age(age_input)
    
    print("\nRetrieving your pet's data")
    print(f"Pet's name: {my_pet.get_name()}")
    print(f"Pet type: {my_pet.get_animal_type()}")
    print(f"Pet's age: {my_pet.get_age()}")

if __name__ == "__main__":
    main()