# Compound Interest
# Programa que pede como entrada um valor inicial, uma taxa em porcentagem e anos, e calcule o valor * (1 + taxa) ** anos
# e imprime com 2 casas

def main():
    initial_value = input("Enter your initial value: ")
    initial_value = limpar_entrada(initial_value)
    amount = input("Enter the fee amount: ")
    amount = limpar_entrada(amount)
    years = float(input("Enter the numbers of years: "))

    print(f"The value after applying interest over {int(years)} years is {calcular(initial_value, amount, years):.2f}")

def calcular(v, a, y):
    return v * ((1 + (a/100)) ** y)

def limpar_entrada(e):
    e = e.replace("$", "")
    e = e.replace("%", "")
    return float(e)

main()