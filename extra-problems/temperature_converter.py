# Temperature Converter
# Programa que recebe como entrada temperatura em Celsius e converte para Fahrenheit e apresenta o resultado com uma casa
# decimal

def main():
    temperature = float(input("Enter a temperature in Celsius: "))
    print(f"The temperature {temperature}°C equivalent to {converter(temperature):.1f}°F")

def converter(t):
    t = (t * (9/5)) + 32
    return t

main()