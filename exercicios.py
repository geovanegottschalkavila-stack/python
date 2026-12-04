def esta_crescente(lista):
    for i in range(len(lista) - 1):
        if lista[i] > lista[i + 1]:
            return False
    return True

print(esta_crescente([1, 2, 3, 4]))      # True
print(esta_crescente([1, 2, 2, 5]))      # True (valores iguais mantêm ordem crescente não decrescente)
print(esta_crescente([1, 5, 3, 8]))      # False (5 é maior que 3)
print(esta_crescente([]))               # True (lista vazia é considerada ordenada)
print(esta_crescente([10]))             # True (lista com 1 elemento já está ordenada)