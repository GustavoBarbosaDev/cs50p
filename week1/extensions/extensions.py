# File Extensions
# Programa que pede como entrada do usuário um nome de arquivo e, em seguida, exibe o tipo de mídia correnpondente ao sufixo
# que o arquivo possui, independente de letra maiúscula ou minúscula.
# Sufixos: .gif, .jpg, .jpeg, .png, .pdf, .txt, .zip
# Se o nome do arquivo terminar com qualquer outro sufixo, ou não possuir algum, o programa exibe 'application/octet-stream'.

def main():

    filename = clean_filename(input("Enter a file name: "))

    print(mime_type(filename))


def clean_filename(f):
    return f.strip().lower()


def mime_type(f):
    match f:
        case f if f.endswith(".gif") :
            return "image/gif"
        case f if f.endswith(".jpg") | f.endswith(".jpeg"):
            return "image/jpeg"
        case f if f.endswith(".png"):
            return "image/png"
        case f if f.endswith(".pdf"):
            return "application/pdf"
        case f if f.endswith(".txt"):
            return "text/plain"
        case f if f.endswith(".zip"):
            return "application/zip"
        case _:
            return "application/octet-stream"

        
main()