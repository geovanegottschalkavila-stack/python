# Classe responsável por armazenar e exibir uma lista de itens.
class ListaDeItens:
    def __init__(self):
        # Inicializa a lista vazia que guardará os itens informados.
        self.itens = []

    def adicionar_itens(self):
        # Repete a leitura até que o usuário digite "parar".
        while True:
            item = input("Digite um item (ou 'parar' para encerrar): ").strip()

            # Encerra o cadastro quando o comando for informado.
            if item.lower() == "parar":
                break

            # Adiciona apenas itens que não estejam vazios.
            if item:
                self.itens.append(item)
                print(f"Item '{item}' adicionado.")
            else:
                print("O item não pode estar vazio.")

    def mostrar_itens(self):
        # Exibe cada item com sua posição na lista.
        print("\nItens adicionados:")
        for indice, item in enumerate(self.itens, start=1):
            print(f"{indice}. {item}")


# Cria a lista, recebe os itens do usuário e mostra o resultado.
lista = ListaDeItens()
lista.adicionar_itens()
lista.mostrar_itens()
