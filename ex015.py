km = float(input('Digite a quantos km foram percorridos '))
dias = int(input('Digite a quantidade de dias que o carro foi alugado: '))
total = (dias * 60) + (km * 0.15)
print(f'O total a pagar é R${total:.2f}')
