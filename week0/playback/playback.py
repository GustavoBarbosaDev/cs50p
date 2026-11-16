# Playback Speed
# Programa que solicita entrada do usuário e, em seguida, imprime a mesma entrada
# substituindo cada espaço por ...

text = input("Enter some text: ")
text = text.split(" ")

print(*text, sep="...")