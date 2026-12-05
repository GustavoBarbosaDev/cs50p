# Meal Time
# Programa que solicita como entrada do usuario um horario e informa se esta na hora de tomar cafe da manha, almocar
# ou jantar. Se nao for nenhuma dessas refeicoes o programa nao exibe nada. O programa considera que a entrada do usuario
# sera no formato de 24 horas, como `#:##` ou `##:##` e que os intervalos de tempo de cada refeicao sao inclusos

def main():
    time = input("Enter a time in 24 hours format: ")
    print(meal_check(time))


def convert(time):
    hour, minute = time.split(":")
    hour = float(hour)
    minute = float(minute) / 60
    return hour + minute


def meal_check(time):
    time = convert(time)

    if 7.0 <= time <= 8.0:
        return "breakfast time"
    elif 12.0 <= time <= 13.0:
        return "lunch time"
    elif 18.0 <= time <= 19.0 :
        return "dinner time"
    else:
        return ""


if __name__ == "__main__":
    main()