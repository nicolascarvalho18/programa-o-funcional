soma = lambda a,b: a + b

print(soma(2, 3))

#sorted -> lambda , lista

strings = ['banana', 'abacaxi', 'laranja', 'uva']

ordernado = sorted(strings, key=lambda x: x[::-1])
print(ordernado)



