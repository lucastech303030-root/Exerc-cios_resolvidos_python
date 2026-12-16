nota1 = float (input('Digite a primeira nota: '))
nota2 = float (input('Digite a segunda nota: '))
media = nota1 + nota2
print('Soma das notas: ' ,media)

if media >= 7:
     print('Aprovado, parabéns !')
elif media > 5 and media  == 6.9:
    print('Recuperação !')
elif media < 5:
    print('Reprovado!!!')


