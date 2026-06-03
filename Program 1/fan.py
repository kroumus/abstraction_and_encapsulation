class Fan:

    SLOW = 1
    MEDIUM = 2
    FAST = 3

    def __init__(self, speed=SLOW, radius=0.5, color="blue", on=False):
        self.__speed = speed
        self.__radius = float(radius)
        self.__color = color
        self.__on = on 

    def get_speed(self):
        return self.__speed

    def set_speed(self):
        if speed in [Fan.SLOW, Fan.MEDIUM, Fan.FAST]:
            self.__speed = speed
        else:
            print("Invalid speed level.")   
    
    def is_on(self):
        return self.__on
    
    def set_on(self, on_state):
        if isinstance(on_state, bool):
            self.__on = on_state

    def get_radius(self):
        return self.__radius
    
    def set_radius(self, radius):
        if radius > 0:
            self.__radius = float(radius)
        else:
            print("Radius must be greater than 0.")

    def get_color(self):
        return self.__color 
    
    def set_color(self, color):
        self.__color = color

    def display_fan_properties(self, name):
        print(f"--- {name} Properties ---")
        print(f"Speed:  {self.get_speed()}")
        print(f"Radius: {self.get_radius()}")
        print(f"Color:  {self.get_color()}")
        print(f"Status: {'ON' if self.is_on() else 'OFF'}")
        print("-" * 25)