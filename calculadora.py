primeiro_numero = float(input("Digite o primeiro número: "))
operacao = input("Digite a operação (+, -, *, /): ")
segundo_numero = float(input("Digite o segundo número: "))

if operacao == "+":
    resultado = primeiro_numero + segundo_numero

elif operacao == "-":
    resultado = primeiro_numero - segundo_numero

elif operacao == "*":
    resultado = primeiro_numero * segundo_numero

elif operacao == "/":
    if segundo_numero != 0:
        resultado = primeiro_numero / segundo_numero
    else:
        print("Erro: Divisão por zero não é permitida.")
        exit()

elif operacao == "//":
    if segundo_numero != 0:
        resultado = primeiro_numero // segundo_numero
    else:
        print("Erro: Divisão por zero não é permitida.")
        exit()


elif operacao == "%":
    if segundo_numero != 0:
        resultado = primeiro_numero % segundo_numero
    else:
        print("Erro: Divisão por zero não é permitida.")
        exit()

elif operacao == "**":
    resultado = primeiro_numero ** segundo_numero


print(f"O resultado da operação é: {resultado}")
