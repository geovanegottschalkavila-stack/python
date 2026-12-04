def gerar_tabuada(numero):
    """"gera e exibe a tabuada de 1 a 10 para o número informado"""
    print(f"\nTabuada do {numero}:")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")

def main():
    try:
        # Solicita o número ao usuário
        entrada = input("Digite um número inteiro para ver a tabuada: ")

        #valida se é inteiro
        número = int(entrada)

        #gera a tabuada
        gerar_tabuada(número)

    except ValueError:
        print("Entrada inválida! Por favor, digite um número inteiro")

if __name__ == "__main__":
    main()