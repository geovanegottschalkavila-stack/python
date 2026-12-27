class pessoa:
    def __init__(self, nome: str, idade: int):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f"Olá meu nome é {self.nome} e tenho {self.idade} anos!!")

nome = input("Digite o seu nome: ")
idade = int(input("Digite sua idade: "))

pessoa = pessoa(nome, idade)

pessoa.apresentar()