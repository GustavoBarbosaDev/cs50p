# Making Faces
# Programa que recebe a entrada do usuário e substitui os emoticons por emojis

def main():
    text = input("Digite um texto com emoticon: ")
    print(convert(text))

def convert(text):
    text = text.replace(":)", "🙂")
    text = text.replace(":(", "🙁")
    return text

main()