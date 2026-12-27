from datetime import date

class Pessoa:
    def __init__(self, nome: str, ano_nascimento: int):
        self.nome = nome
        self.ano_nascimento = ano_nascimento
        self.idade = self.calcular_idade()

    def calcular_idade(self, ano_referencia: int | None = None) -> int:
        ano = date.today().year if ano_referencia is None else ano_referencia
        self.idade = ano - self.ano_nascimento
        return self.idade

    def aniversario(self) -> int:
        self.idade += 1 
        return self.idade

nome = input("Digite o seu nome: ")
ano = int(input("Digite o ano de nascimento: "))

pessoa = Pessoa(nome, ano)
print(f"{pessoa.nome} tem {pessoa.idade} anos.")

#Exemplo: se fez aniversároio este ano
pessoa.aniversario()
print(f"Apos o aniversário: {pessoa.idade} anos.")