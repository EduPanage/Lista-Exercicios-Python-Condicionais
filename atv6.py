import os, time

"""
    Atividade 6

    Objetivo: Escreva um programa que receba 3 notas que deverão ser informadas pelo usuário e calcule a média, informando se o aluno em questão foi aprovado, foi para recuperação ou reprovado.

"""

n1 = float(input('\n\nInforme a primeira nota: '))
n2 = float(input('\n\nInforme a segunda nota: '))
n3 = float(input('\n\nInforme a terceira nota: '))

avg = (n1 + n2 + n3) / 3

print('\n\nCalculando a media...')
time.sleep(2)
os.system('cls')

print(f'\n\nA media do aluno foi: {avg:.2f}.')
if avg >= 7:
    print('\nStatus: Aprovado!')
    time.sleep(3)
    os.system('cls')
elif 5 <= avg < 7:
    print('\nStatus: Recuperacão!')
    time.sleep(3)
    os.system('cls')
elif avg < 5:
    print('\nStatus: Reprovado!')
    time.sleep(3)
    os.system('cls')