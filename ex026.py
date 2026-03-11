frase = str(input('Digite uma frase qualquer: '))

print(f'A letra "a" apareceu {frase.count('a')} vezes')
print(f'A primeira letra "a" aparece na posição {frase.find('a') + 1}')
print(f'A ultima letra "a" aparece na posição {frase.rfind('a') + 1}')