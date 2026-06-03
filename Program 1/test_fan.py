from fan import Fan

def test_fan():
    fan_1 = Fan(speed=Fan.FAST, radius=10, color="yellow", on=True)

    fan_2 = Fan(speed=Fan.MEDIUM, radius=5, color="blue", on=False)

    fan_1.display_fan_properties("fan_1")
    
    fan_2.display_fan_properties("fan_2")

if __name__ == "__main__":
    test_fan()