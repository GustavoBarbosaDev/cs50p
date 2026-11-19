# Average of Three
# Programa que aceita três números como entrada e calcula a média deles com duas casas decimais

def main():
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    c = float(input("Enter the third number: "))

    average = (a + b + c) / 3
    print(f"The average if these three numbers is: {average:.2f}")

main()