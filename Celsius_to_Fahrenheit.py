def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


temperature_c = float(input("Enter temperature in Celsius: "))
temperature_f = celsius_to_fahrenheit(temperature_c)

print(f"{temperature_c}°C is {temperature_f:.1f}°F")
