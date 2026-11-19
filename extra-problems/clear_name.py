# Clear Name
# Programa que aceita uma string como entrada e remove espaços extras no início e no final, além de capitalizar a primeira
# letra de cada palavra.

def main():
    name = input("Type your name with extra spaces: ")
    clear_name = name.strip()
    print(f"Hello, {clear_name.title()}!")

main()