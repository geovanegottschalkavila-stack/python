class Pessoa:
    def __init__ (self, nome, idade, altura):
        self.nome = nome
        self.idade = idade
        self.altura = altura

    def Apresentar(self):
        print(f"Ola meu nome é: {self.nome}, tenho {self.idade} anos, e {self.altura} de altura!")

class Estudante(Pessoa):
    def __init__ (self,nome, idade, altura, matricula, notas, nivel_ensino):
        super(). __init__(nome, idade, altura)
        self.matricula = matricula
        self.notas = notas
        self.nivel_ensino = nivel_ensino

        



    


p1 = Estudante("Geovane", 32, 1.84, 78, 10, "ensino medio")

p1.Apresentar()