import sys  

lista = [x ** 2 for x in range(10)]
gerador = (x ** 2 for x in range(10))

print("memoria compreensao de lista:", sys.getsizeof(lista))
print("memoria gerador:", sys.getsizeof(gerador))

print("Valores da lista:")
for valor in lista:
    print(valor)