import os, time

pessoa = {
    'nome': 'Eduardo',
    'idade': 22,
    'cidade': 'Dourados'
}

print(f'\n\nIdade: {pessoa["idade"]}')
time.sleep(3.5)
os.system('cls')

print('\n\nAtualizando idade...\n\n')
pessoa['idade'] = 23
time.sleep(1)
print(f'Idade: {pessoa["idade"]}\n\n')
time.sleep(3.5)
os.system('cls')

print('\n\nAdicionando profissao ao dicionario...\n\n')
pessoa['profissao'] = 'freelancer'
time.sleep(1)
print(f'Profissao: {pessoa["profissao"]}')
time.sleep(3.5)
os.system('cls')

print('\n\nRemovendo profissao do dicionario...')
pessoa.pop('profissao', None)
time.sleep(1)
profissao = pessoa.get('profissao', 'Vazio')
print(f'\n\nProfissao: {profissao}')
print(f'\n\n{pessoa}')
time.sleep(3.5)
os.system('cls')

print('\n\nBuscando numero dentro do dicionario novo...')
numeros = [1,2,4,5]

aux = False
for numero in numeros:
    if numero == 3:
        print('\n\nNumero encontrado!\n\n')
        aux = True

if aux == False:
    print('\n\nNumero nao encontrado!')
time.sleep(3.5)
os.system('cls')


print('\n\nIniciando contagem de palavras...')
time.sleep(2)
palavras = ['cao', 'cao', 'cao']
cont = 0

for palavra in palavras:
    if palavra == 'cao':
        cont += 1

print(f'Numero de repeticoes: {cont}')    