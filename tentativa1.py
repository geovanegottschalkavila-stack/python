class IMPOSTO:
    def __init__(self, nome, salario, imposto):
        self.nome = nome
        self.salario = salario
        self.imposto = imposto

    def calcular_imposto(self) -> float:
        return self.salario - self.imposto

nome = input("Digite o Nome do funcionário: ")
salario = float(input("Digite o salário do funcionário: "))
imposto = float(input("Digite o valor de imposto a descontar"))

Valor_a_receber = IMPOSTO(nome, salario, imposto)

print(f"o valor a receber é:",Valor_a_receber.calcular_imposto())