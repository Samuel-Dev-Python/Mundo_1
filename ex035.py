a = float(input('Digite o valor dessa reta:'))
b = float(input('Digite o valor dessa reta:'))
c = float(input('Digite o valor dessa reta:'))

if a < b + c and b < c + a and c < a + b: 
    print('Os valores formam um triângulo')
else:
    print('Os valores não formam um triângulo')
