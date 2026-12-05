# Home Federal Saving Bank
# Programa que solicita como entrada do usuário uma saudação. Se a saudação começar com "hello" exiba US$ 0. Se a saudação começar com "h"
# mas não for "hello", exiba US$ 20. Caso contrário, exiba US$ 100. Ignora qualquer espaço em branco no início da saudação e trata a 
# entrada sem diferenciar lestra maiúsculas de minúsculas

def main():
    greeting = input("Enter a greeting: ")

    greeting = clean_greeting(greeting)

    if greeting.startswith("hello"):
        print("$0")
    elif greeting.startswith("h"):
        print("$20")
    else:
        print("$100")

def clean_greeting(a):
    return a.strip().lower()

main()
