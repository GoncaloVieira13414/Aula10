soma=0
frase= input("")
letra= input("")
for x in frase:
    if x == letra:
        soma += 1
print(f"A letra {letra} aparece na {soma} vezes.")