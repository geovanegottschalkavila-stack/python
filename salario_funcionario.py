class funcionario:
    def __init__(
            self,
            nome : str,
            valor_hora : float,
            horas_trabalhadas : float,
            numero_filhos : int,

    ):
        self.nome = nome
        self.valor_hora = valor_hora
        self.horas_trabalhadas = horas_trabalhadas
        self.numero_filhos = numero_filhos

    def calcular_salario_bruto(self) -> float:
        return self.valor_hora * self.horas_trabalhadas

    def calcular_salario_familha(self) -> float:
        return 24.30 * self.numero_filhos

    def calcular_inss(self) -> float:
        bruto = self.calcular_salario_bruto()

        if bruto <= 1621.00:
            return bruto * 0.075
        elif bruto <= 2902.84:
            return (bruto - 1621.00) * 0.09 + 121.58
        elif bruto <= 4354.27:
            return (bruto - 2902.84) * 0.12 + 236.94
        elif bruto <= 8475.55:
            return(bruto - 4354.27) * 0.14 + 522.51
        else:
            return 988.09

    def calcular_salario_liquido(self) -> float:
        bruto = self.calcular_salario_bruto()
        inss = self.calcular_inss()
        salario_familha = self.calcular_salario_familha()
        return bruto - inss + salario_familha

# Exemplo de uso
if __name__ == "__main__":
    func = funcionario(
        nome="Ana Silva", valor_hora=25.00, horas_trabalhadas=160, numero_filhos=2
    )

    print(f"Funcionário: {func.nome}")
    print(f"Salário Bruto: R$ {func.calcular_salario_bruto():.2f}")
    print(f"Salário Família: R$ {func.calcular_salario_familha():.2f}")
    print(f"INSS: R$ {func.calcular_inss():.2f}")
    print(f"Salário Líquido: R$ {func.calcular_salario_liquido():.2f}")