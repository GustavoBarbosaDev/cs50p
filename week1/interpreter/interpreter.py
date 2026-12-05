# Math Interpreter
# Programa que pede como entrada do usuário uma expressão aritmética e retorna o resultado no formato float com uma casa
# decimal. O programa assume x y z como o formato de entrada, com espaços entre os números e o operador
# x -> inteiro
# y -> operador (+, -, *, /)
# z -> inteiro

def main(): 

    expression = input("Enter an expression: ")

    x, y, z = expression.split(" ")

    print(f"{calculate(x, y, z):.1f}")


def calculate(x, y, z):
    match y:
        case "+":
            return float(x) + float(z)
        case "-":
            return float(x) - float(z)
        case "*":
            return float(x) * float(z)
        case "/":
            return float(x) / float(z)


main()