n1 = float(input("Insira um número: "))

operacoes = ["+","-","*","/"]

while True:
    operacao = input ("Escolha a operação (+, -, * ou /): ")
    if operacao in operacoes:
        break
    else:
        print ("Operação Inválida")

n2 = float(input("Insira outro número: "))

if operacao == "+":
    resultado = n1 + n2
    print (f"Resultado: {resultado:.2f}")
elif operacao == "-":
    resultado = n1 - n2
    print (f"Resultado: {resultado:.2f}")
elif operacao == "/":
    resultado = n1/n2
    print (f"Resultado: {resultado:.2f}")
elif operacao == "*":
    resultado = n1 * n2
    print (f"Resultado: {resultado:.2f}")