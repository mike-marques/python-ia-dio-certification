# 6️⃣ Palíndromo
# Recebe uma palavra e verifica se ela é um palíndromo, ou seja, se é igual quando invertida.

palavra = input("Digite uma palavra: ").lower().replace(" ", "")
if palavra == palavra[::-1]:
    print("É um palíndromo!")
else:
    print("Não é um palíndromo.")