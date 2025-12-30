def get_mpg(miles, gallons):
    """Calculates miles per gallon"""
    #How would i write the calculation here
    mpg = miles / gallons
    return mpg

def get_kml(km, liters):
    """Calculates Km / liter"""
    # How would I write the calculation here
    kml = km/ liters
    return kml

if __name__ == '__main__':
    # This only runs if you do: python3 logic.py
    # It will NOT run if you start app.py
    print("Logic module has been loaded for testing!")
    print(get_mpg(300, 10))