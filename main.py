# Asking the user for the temperature in the user's area.
temp = int(input(("Please type the temperature in Celsius(C) in your area: ")))

# Printing Advice
print("Weather Report Advice:")
print("Temperature =", temp)
if temp < 15:
        print("It is too cold outside. Please wear a jacket. I would recommend some hot chocolate.")
elif temp < 20 > 15:
        print("It is a cool temperature. I advise wearing light jackets.")
elif temp < 30 > 20:
        print("It is slightly warm. I would recommend a cold drink.")
elif temp < 40 > 30:
        print("It is very hot. Please drink large amounts of water to avoid getting dehydrated.")
else:
        print("It is extremely hot, please wear sunscreen and avoid going outside. Please drink water.")