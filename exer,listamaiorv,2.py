compras = []

for i in range(6):
    itens = int(input(f"Digite os numeros: "))
    compras.append(itens)

print("Itens:", compras)
print("Maior valor", max(compras))