def convert_c_to_f(temp_in_celci):
    temp_in_fahrenheit = (temp_in_celci * 9/5) + 32
    return temp_in_fahrenheit

temperature_in_f = convert_c_to_f(50)
print(temperature_in_f)

