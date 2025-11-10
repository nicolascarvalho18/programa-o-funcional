# evitando efeitos colaterais

lista = [1, 2, 3, 4, 5]

def duplicar_elementos(lista):
    nova_lista = []
    for elemento in lista:
        nova_lista.append(elemento * 2)
    return nova_lista