temp = int(input("What is the temperature outside in Celsius? "))
if temp > 25:
    print("It's going to be very hot, so you don't need anything over your T-shirt.")
elif temp <= 25 and temp >= 15:
    print("It might be a bit cold, so you might need a sweater.")
elif temp <= 15 and temp >= 5:
    print("You might need to wear a light jacket because it might be colder than usual.")
else:
    print("It's going to be freezing outside, you might need to wear a winter jacket and a hat and gloves.")