#reduce 


from functools import reduce

numeros = [1, 2, 3, 4, 5]
soma_total = reduce(lambda a, b: a + b, numeros)
print(soma_total)

maior_valor = reduce(lambda a, b: a if a > b else b, numeros)
print(maior_valor)