salario = float(input('Digite seu salário: R$'))
if salario >= 1250.00: 
    salario_aumento = (salario * 0.1) + salario
else:
    salario_aumento = (salario * 0.15) + salario

print(f'Seu salário com reajuste agora é R${salario_aumento:.2f}')
