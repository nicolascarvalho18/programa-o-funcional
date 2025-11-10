#compreensao de lista 
numeros = [1, 2, 3, 4, 5]

tripicar = [x * 3 for x in numeros ]

print(tripicar)

tripicar_lambda = [(lambda x: x * 3)(x) for x in numeros]
print(tripicar_lambda)

palavras = ["python", "java", "c++", "javascript"]
tamanhos = [len(palavra) for palavra in palavras]
print(tamanhos)