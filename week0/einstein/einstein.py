# Einstein
# Programa que recebe como entrada um valor inteiro representado a massa em quilogramas e calcula a energia equivalente
# usando a equação de Einstein E = mc², onde c é a velocidade da luz no vácuo (aproximadamente 3 x 10^8 m/s).

mass = int(input("Enter your mass in kilograms: "))
e = mass * (3 * (10**8))**2

print(e)