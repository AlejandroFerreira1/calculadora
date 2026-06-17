primeiro_numero = float(input("Digite o primeiro número: "))
operacao = input("Digite a operação (+, -, *, /): ")
segundo_numero = float(input("Digite o segundo número: "))
resultado = 0

if operacao == "+":
    resultado = primeiro_numero + segundo_numero
elif operacao == "-":
    resultado = primeiro_numero - segundo_numero
elif operacao == "*":
    resultado = primeiro_numero * segundo_numero
elif operacao == "/":
    resultado = primeiro_numero / segundo_numero

print(f"O resultado da operação é: {resultado}")
