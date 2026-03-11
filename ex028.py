import random
print('Tente adivinhar oq o pc esta pensando')
num = int(input('Escolha um número entre 0 e 5: '))
pc = random.randint(0, 5)
if num == pc:
    print('Voçê acertou!')
else:
    print('Voçê perdeu!')
