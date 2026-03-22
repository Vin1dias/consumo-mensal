#Programa para calcular o gasto mensal de determinado aparelho
#Autor: Vinícius Dias Barrientos

#Entrada
aparelho = input ("Qual o nome do aparelho? ")
potencia = int(input("Qual a potência do aparelho em Wats? "))
tempo = int(input("Qual o tempo médio diário de uso do aparelho em horas? " ))

#Processamento
consumo_mensal = (potencia * tempo * 30) / 1000
preço_mes = consumo_mensal * 0.75

#Saída
print(f"O aparelho analisado é: {aparelho}")
print(f"O consumo mensal estimado é de {consumo_mensal} Kwh/mês")
print(f"O valor gasto por mês desse aparelho é de {preço_mes} R$")