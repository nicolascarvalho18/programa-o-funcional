# compreensao em dicionarios 

quadrados_dict = {x: x*x for x in range(6)}
print(quadrados_dict)

orginal = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5}
# inverter chaves e valores
invertido = {valor: chave for chave, valor in orginal.items()}
print(invertido)