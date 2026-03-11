import math
cat_adj = float(input('Digite o valor do cateto adjacente: '))
cat_op = float(input('Digite o valor do cateto oposto: '))

print(f'A hipotenusa é {math.hypot(cat_adj, cat_op):.2f}')
