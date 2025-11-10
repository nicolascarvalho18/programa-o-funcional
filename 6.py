#imatubilidade
dados = (1, 2, 3, 4, 5)


#lista nao sao imutaveis
dados2 = [1, 2, 3, 4, 5]

nova_lista = [x * 2 for x in dados2]
print(nova_lista)
print(dados2)

dict = {1,2,3}
conj_frozen = frozenset({1,2,3})
print(conj_frozen)

def adicionar_elemento(conjunto, elemento):
    novo_conjunto = conjunto.union({elemento})
    return novo_conjunto