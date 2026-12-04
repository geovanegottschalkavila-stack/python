def verificar_e_par(num):
    if num % 2 == 0:
        return True
    else:
        return False

numero = int(input("Digite um valor pra saber se é par: "))

if verificar_e_par(numero):
    print("É par")
else:
    print("É impar")