# Text Cleaner
# Programa que devolve o texto "   OLÁ   :)   MUNDO  " limpo, sem espaços extras, em minusculas e com :) trocado por emoji

def main():
    text = "   OLÁ   :)   MUNDO  "
    text = clean_text(text)
    print(text)


def clean_text(text): 
    words = text.lower().replace(":)", "🙂").split()
    return " ".join(words)


main()