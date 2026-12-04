def verificar_maior(n1, n2):
    if n1 > n2:
        return "primeiro maior"
    else:
        return "segundo maior"

numero1 = int(input("Digite pra saber o maior:"))
numero2 = int(input("Digite pra saber o maior:"))

print(verificar_maior(numero1 , numero2))