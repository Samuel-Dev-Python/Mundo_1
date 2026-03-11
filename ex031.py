distancia = float(input('Digite a distância da viagem: KM'))
if distancia <= 200:
    valor = distancia * 0.50
else: 
    valor = distancia * 0.45

print(f'A passagem custou R${valor:.2f}')
