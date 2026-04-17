lst_vazia_meses = [] # lista vazia 
lst_meses = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho']

print(lst_meses[0]) # Primeiro
print(lst_meses[2]) # Índice 2 (Terceiro Elemento)
print(lst_meses[-1]) # Último
print(lst_meses[-2]) # Penúltimo

# Fatiamento

print(lst_meses[2:]) # Imprime a partir do índice 2 até o final. 
print(lst_meses[:3]) # Imprime do ínicio ao (3-1) 
print(lst_meses[2:4]) # Imprime a partir do 2 até o 4-1 

# print(lst_vazia_meses)
print(lst_meses)

# For em lista

for m in lst_meses:
    print(m)