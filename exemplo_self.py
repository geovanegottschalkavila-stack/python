class calculadora:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def somar(self):
        return self.num1 + self.num2

    def subtrair(self):
        return self.num1 - self.num2

    def multiplicar(self):
        return self.num1 * self.num2

    def dividir(self):
        return self.num1 / self.num2 if self.num2 != 0 else "Erro caracter inválido!!!"

a = int(input("Digite o primeiro valor: "))
b = int(input("Digite o segundo valor: "))
op = input("Operação: +, -, *, /")

calc = calculadora(a, b)

if op == "+":
    print(calc.somar())
elif op == "-":
    print(calc.subtrair())
elif op == "*":
    print(calc.multiplicar())
elif op == "/":
    print(calc.dividir())

else:
    print("Operação inválida!!!!")