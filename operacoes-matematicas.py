# 3️⃣ Operações Matemáticas
# Solicita dois números e realiza uma operação básica entre eles.
# Neste exemplo, vamos realizar soma, subtração, multiplicação e divisão.

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2 if num2 != 0 else "Divisão por zero não permitida"

print("Soma:", soma)
print("Subtração:", subtracao)
print("Multiplicação:", multiplicacao)
print("Divisão:", divisao)