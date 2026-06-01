# Weather recommendation system using elif

temperature = float(input("Enter the current temperature in Celsius: "))
if temperature >= 30:
    print("It's hot outside. Stay hydrated and wear light clothing.")
elif temperature >= 20:
    print("The weather is warm. Enjoy your day!")
elif temperature >= 10:
    print("It's a bit chilly. Consider wearing a jacket.")
elif temperature >= 0:
    print("It's cold. Make sure to bundle up!")
else:
    print("It's freezing! Stay indoors if possible and keep warm.")


