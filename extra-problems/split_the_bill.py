# Split The Bill
# Programa que pode como entrada do usuário o valor em $, a gorjeta em porcentagem, o número de pessoas e ao final imprime
# quanto cada um deve pagar

def main():
    dollars = input("Enter how much you spent: ")
    percent = input("Enter the percentage you would like to leave as a tip: ")
    number_of_people = int(input("Enter the number of the people to split the bill with: "))

    bill = dollars_to_float(dollars)
    tip_percent = percent_to_float(percent)
    tip = bill * tip_percent
    total = bill + tip
    per_person = total / number_of_people

    print(f"each one will pay ${per_person:.2f}")


def dollars_to_float(d):
    dollars = d.replace("$", "")
    return float(dollars)


def percent_to_float(p):
    percent = p.replace("%", "")
    return float(percent) / 100


main()