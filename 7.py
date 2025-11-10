#funcoes puras 

def eh_positivo(n):
     return n > 0

print(eh_positivo(5))   # True
print(eh_positivo(-3))  # False
 
def calcular_cubo(n):
     return n ** 3
print(calcular_cubo(3))  # 27