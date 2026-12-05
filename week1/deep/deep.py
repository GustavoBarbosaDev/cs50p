# Deep Thought
# Programa que pede como entrada do usuário a resposta para a Grande Pergunta sobre a Vida, o Universo e Tudo mais, retornando "yes" 
# caso o usuário digite 42 (independente de letra maiúscula ou minuscula) "forty-two" ou "forty-two" e Caso contrário, exibe "no".

def main():
    answer = input("What is the answer to the Great Question of Life, the Universe, and Everything? ")
    answer = clean_answer(answer)
    
    if answer == "42" or answer == "forty-two" or answer == "forty two":
        print("Yes")
    else:
        print("No")


def clean_answer(a):
    return a.strip().lower()


main()