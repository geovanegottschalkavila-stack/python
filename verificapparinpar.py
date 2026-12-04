def verificar_par_impar(numero):
    if numero % 2 == 0:
        return "Par"
    else:
        return "Ímpar"

num = int(input("Digite um número: "))
print(verificar_par_impar(num))