class ListadeItens:
    def __init__(self):
        self.itens = []

    def adicionar_itens(self):
        while True:
            item = input("Digite um novo item ou 'parar' pra sair:  ").strip()

            if item.lower() == 'parar':
                break

            if item:
                self.item.append(item)
                print(f"item {item} adicionado.")

            else:
                print("item não pode estar vazio")

    def mostrar_itens(self):
        print("itens adicionados: ")
        for indice, iten in enumrate(self.item, start=1):
            print("{indice},{item}")

lista = ListadeItens()
lista.adicionar_itens()
lista.mostrar_itens()
