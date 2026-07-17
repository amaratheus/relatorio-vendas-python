# =========================================
# Projeto: Análise de Vendas
# Autor: Matheus Amaral
# Objetivo: Gerar insights básicos de vendas
# =========================================

# Projeto: Relatório de Vendas em Python

print("===== RELATÓRIO DE VENDAS =====")

# Entrada de vendas pelo usuário
vendas = []

quantidade = int(input("Quantas vendas deseja analisar? "))

for i in range(quantidade):
    valor = float(input(f"Digite o valor da {i + 1}ª venda: R$ "))
    vendas.append(valor)

# Cálculos principais
total = sum(vendas)
quantidade_vendas = len(vendas)
media = total / quantidade_vendas
maior = max(vendas)
menor = min(vendas)

# Contadores
acima_200 = 0
abaixo_200 = 0

for venda in vendas:
    if venda >= 200:
        acima_200 += 1
    else:
        abaixo_200 += 1

# Porcentagens
porcentagem_acima = (acima_200 / quantidade_vendas) * 100
porcentagem_abaixo = (abaixo_200 / quantidade_vendas) * 100

# Exibição do relatório
print("\n===== RESULTADO =====")
print(f"Total vendido: R$ {total:.2f}")
print(f"Quantidade de vendas: {quantidade_vendas}")
print(f"Média de vendas: R$ {media:.2f}")
print(f"Maior venda: R$ {maior:.2f}")
print(f"Menor venda: R$ {menor:.2f}")
print(f"Vendas acima de R$200: {acima_200}")
print(f"Vendas abaixo de R$200: {abaixo_200}")
print(f"Percentual acima de R$200: {porcentagem_acima:.1f}%")
print(f"Percentual abaixo de R$200: {porcentagem_abaixo:.1f}%")

# Validação
if acima_200 + abaixo_200 == quantidade_vendas:
    print("\n Dados conferem (100%)")
else:
    print("\n Erro nos cálculos")