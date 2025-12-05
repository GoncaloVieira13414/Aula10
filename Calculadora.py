#listas

print("Escolhe dois números!")
a= int(input("Introduza aqui:"))
b= int(input("Introduza aqui:"))
escolha= int(input("Introduz aqui:"))
print()
def Soma(a,b):
    global res
    res = a+b
    return res
def Subtrair(a,b):
    global res
    res = a-b
    return res
def Dividir(a,b):
    global res
    res = a/b
    return res
def Multiplicar():
    global res
    res = a*b
    return res

while escolha != 0:
    if escolha == 1:
        Soma(a,b)
        print(f"{a} + {b} = {res}")
        print()
    if escolha == 2:
        Subtrair(a,b)
        print(f"{a} - {b} = {res}")
        print()
    if escolha == 3:
        Dividir(a,b)
        print(f"{a} / {b} = {res}")
        print()
    if escolha == 4:
        Multiplicar(a,b)
        print(f"{a} * {b} = {res}")
        print()
    print("Queres continuar? Se sim (A) se não (B)")
