# Lista de números de 1 a 10
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Filtra apenas os números pares
pares = filter(lambda x: x % 2 == 0, numeros)

# Dobra o valor de cada número par
pares_dobrados = map(lambda x: x * 2, pares)

# Converte o resultado em uma lista
resultado = list(pares_dobrados)

# Exibe o resultado final
print(resultado)
