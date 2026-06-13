#Temperature Advice
def get_temp(message):
    # Asking for the temperature in the users area.
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please type the temperature in your area.")

def get_unit():
    # Asking if it is Centigrade or Fahrenheit.
    while True:
        unit = input("Type C for Celsius or F for Fahrenheit: ").strip().upper()

        if unit == "C" or unit == "F":
            return unit

        print("Please type only C or F.")

def get_unit():
    # Ask again until the user types C or F
    while True:
        unit = input("Type C for Celsius or F for Fahrenheit: ").strip().upper()
        
        if unit == "C" or unit == "F":
            return unit

        print("Please type only C or F.")
def advice(celsius):
    # Advice based on the degree in the user's area.
    if celsius < 15:
        return "It is too cold outside. Please wear a jacket. I would recommend some hot chocolate."
    elif celsius < 20 > 15:
        return "It is a cool temperature. I advise wearing light jackets."
    elif celsius < 30 > 20:
        return "It is slightly warm. I would recommend a cold drink."
    elif celsius < 40 > 30:
        return "It is very hot. Please drink large amounts of water to avoid getting dehydrated."
    else:
        return "It is extremely hot, please wear sunscreen and avoid going outside. Please drink water."


print("Temperature Advice Program")

unit = get_unit()
temp = get_temp("Enter the temperature in your area: ")

# Change Fahrenheit to Celsius and Vice Versa.
if unit == "F":
    celsius = (temp - 32) * 5 / 9
    fahrenheit = temp
else:
    celsius = temp
    fahrenheit = (temp * 9 / 5) + 32

# Show the Weather Report.
print("\nWeather Report")
print("Celsius:", round(celsius, 2), "°C")
print("Fahrenheit:", round(fahrenheit, 2), "°F")
print("Advice:", advice(celsius))