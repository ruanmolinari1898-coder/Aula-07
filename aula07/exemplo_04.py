pessoa_vazio = {}

pessoa = {}
pessoa['Nome'] = 'João'
pessoa['Idade'] = 25
pessoa['Cidade'] = 'Niterói'
print(pessoa)

# Acessando uma chave

print(pessoa['Cidade'])

# Alternado o valor 

pessoa['Idade'] = 30
print(pessoa)

# Chave nova

pessoa['Profissao'] = 'Programador'
print(pessoa)

# Deletando uma chave

del pessoa['Cidade']
print(pessoa)

