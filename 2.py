#map

numeros = [1, 2, 3, 4, 5]

dobro = list(map(lambda x: x * 2, numeros))
print(dobro)

celsius = [0, 10, 20, 30, 40, 50]

fahrenheit = list(map(lambda x: (x * 9/5) + 32, celsius))
print(fahrenheit)