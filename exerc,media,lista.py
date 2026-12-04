notas = []

for i in range(5):
    nota = float(input("Digite as notas:"))
    notas.append(nota)

    media = sum(notas) / len(notas)

print("Notas:", notas)
print("Média:", media)
