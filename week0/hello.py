# Pergunta qual o nome do usuário e imprime uma saudação presonalizada.

# Peça ao usuário para digitar seu nome
name = input("What's your name? ")

name = name.strip() # Remove espaços em branco de uma string
# name = name.capitalize() -> Transforma o primeiro caractere em maiúsculo e o restante em minúsculo
name = name.title()

# Diga olá ao usuário
print(f"Hello, {name}! Nice to meet you!")
