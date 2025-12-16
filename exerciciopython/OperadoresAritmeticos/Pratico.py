#Atividade envolvendo Operaçoes Aritmetica  

#Exemplo 1 Operadores Soma e Substração:
soma = 5 + 5
print(soma)
subtração = 10 - 7
print(subtração)
 
#Exemplo 2 Multipicação, Divisão, divisão inteira
Multiplicação =  5  * 5
print(Multiplicação)
divisao = 10 / 2
print(divisao)



# Como fazer o dobro, triplo e a raiz quadrada de um número

n = float(input('Digite um número: '))

dobro = n * 2
triplo = n * 3
raiz = n ** 0.5   # ou (1/2)

print('O dobro de {} vale {}.'.format(n, dobro))
print('O triplo de {} vale {}.'.format(n, triplo))
print('A raiz quadrada de {} vale {}.'.format(n, raiz))

#07 Média Aritmetica: Tire a Media aritmetica de um aluno que tirou 7 e 6 em portugues e matematica
Portugues = float(input('Quanto esse aluno tirou em portugues?  '))
Matematica = float(input('Quanto esse aluno tirou em matematica?    '))
media = (Portugues + Matematica) / 2
print(media)


primeiraNota = float(input("qual é a primeira nota?"))
segundaNota = float(input("Qual é a segunda nota?"))

media = (primeiraNota + segundaNota) / 2
print('sua media é: ', media)

#EXERCICIO08: Conversor de Medidas

Medida = float(input("Uma distancia em metro: "))
centimentros = Medida * 100
milimetros = Medida * 1000

print('A media de {}n corresponde a {}centimetro e {}milimetro'.format(Medida, centimentros, milimetros))

#Exercicio 09:  Tabuada
número = int(input('digite um numero para voce poder visualizar a tabuada:  '))   
print('-'* 10)
print('{} x {} é = {}'.format(número,1, número*1))
print('{} x {} é = {}'.format(número,2,número*2))
print('{} x {} é = {}'.format(número,3,número*3))
print('{} x {} é = {}'.format(número,4,número*4))
print('{} x  {} é = {}'.format(número,5,número*5))
print('{} x {} é = {}'.format(número,6,número*6))
print('{} x {} é = {}'.format(número,7,número*7))
print('{} x {} é = {}'.format(número,8,número*8))
print('{} x {} é = {}'.format(número,9,número*9))
print('{} x {} é = {}'.format(número,10,número*10))
print('-'* 10) #Para Formatação da tabela

#Exercicio 10: Conversor de Moedas. Crie um programa que leia quanto dinheiro de uma pessoa tem na carteira e mostre quanyos dolares ela pode comprar.
#Considere que o US$1.0 = R$5.27

real = float(input('Quanto voce tem na carteira? R$'))
dólar = real / 5.27
print('Com R${:.2f} você pode  comprar U${:.2f}'.fomat(real, dólar))

#Exercicio 12: Desconto; Faça um alogritmo que leia o preço de um produto e mostre seu novo preço com 5% de desconto
Preço = float(input('qual é o preço do produto? R$'))
Desconto = Preço - (Preço * 5 / 100)
print('O produto que custava R${}, na promoção com desconto de 5% vai custar R${}'.format(Preço, Desconto))
#Exercicio 13: Faça um algoritmo que leia o salario antigo que o funcionario ganhava, e quanto ele ta recebendo o novo salario com aumento de 15%
Salario = float(input('Quanto o funcionario recebia?'))
SalarioNovo = Salario + (Salario * 15 / 100)
print('o funcionario recebia {:.2f}, com o acrescimo de 15% o funcionario recebe {:.2f}.')