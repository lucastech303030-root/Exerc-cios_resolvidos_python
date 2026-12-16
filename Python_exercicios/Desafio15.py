dias = int (input('Dias alugados: '))
km = float (input('Km rodados: '))
pago = dias * 60
finalKm = km * 0.15
valorFinal = pago + finalKm


print('Dias pagos: R${} \nKm rodados: Km {} \nValor total a pagar: R${}'.format(pago,finalKm,valorFinal))
