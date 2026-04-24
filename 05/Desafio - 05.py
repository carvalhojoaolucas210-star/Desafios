import random
import numpy as np



# EXERCICIO 1 - Matriz 3x3 com numeros aleatorios

print("=" * 50)
print("EXERCICIO 1 - Matriz 3x3 com numeros aleatorios")
print("=" * 50)

matriz = [[0, 0, 0],
          [0, 0, 0],
          [0, 0, 0]]

for i in range(3):
    for j in range(3):
        matriz[i][j] = random.randint(1, 100)
# random serve para atribuir valores aleatorios 
print("Matriz 3x3 com numeros aleatorios:")
for linha in matriz:
    print(linha)



# EXERCICIO 2 - Soma de duas matrizes de vendas

print("\n" + "=" * 50)
print("EXERCICIO 2 - Soma de duas matrizes de vendas")
print("=" * 50)

vendas_semana1 = [[100, 200, 150],
                  [300, 250, 180],
                  [90, 120, 200]]

vendas_semana2 = [[80, 170, 130],
                  [310, 200, 160],
                  [95, 100, 220]]

total_vendas = [[0, 0, 0],
                [0, 0, 0],
                [0, 0, 0]]

for i in range(3):
    for j in range(3):
        total_vendas[i][j] = vendas_semana1[i][j] + vendas_semana2[i][j]

print("Vendas Semana 1:", vendas_semana1)
print("Vendas Semana 2:", vendas_semana2)
print("Total de Vendas:", total_vendas)


# EXERCICIO 3 - Matriz de alunos e medias por linha

print("\n" + "=" * 50)
print("EXERCICIO 3 - Matriz de alunos e medias por linha")
print("=" * 50)
dados_alunos = np.array([
    [7.5, 8.0, 9.0],
    [6.0, 7.5, 8.5],
    [9.0, 9.5, 10.0],
    [5.5, 6.0, 7.0],
])

medias = np.mean(dados_alunos, axis=1)
print("Notas dos alunos (linhas=alunos, colunas=provas):")
print(dados_alunos)
print("\nMedias por aluno:", medias)
for i, media in enumerate(medias):
    print("  Aluno " + str(i + 1) + ": " + str(round(media, 2)))


# EXERCICIO 4 - Determinante de matriz 3x3

print("\n" + "=" * 50)
print("EXERCICIO 4 - Determinante de matriz 3x3")
print("=" * 50)

coeficientes = np.array([
    [2, 1, -1],
    [1, 3, 1],
    [-1, 2, 4]
])

determinante = np.linalg.det(coeficientes)

print("Matriz de coeficientes:")
print(coeficientes)
print("\nDeterminante: " + str(round(determinante, 2)))

if determinante != 0:
    print("O sistema E resolvivel (det != 0 = solucao unica).")
else:
    print("O sistema NAO e resolvivel (det = 0).")


# EXERCICIO 5 - Transposta x precos = totais

print("\n" + "=" * 50)
print("EXERCICIO 5 - Transposta x precos = totais")
print("=" * 50)

estoque = np.array([
    [50, 30],
    [20, 45],
    [60, 10],
])

precos = np.array([
    [10.0, 12.0],
    [25.0, 28.0],
    [5.0, 6.0],
])

precos_transposto = precos.T   # shape (2, 3)

totais = np.dot(precos_transposto, estoque)

print("Estoque (3 produtos x 2 lojas):")
print(estoque)
print("\nPrecos (3 produtos x 2 periodos):")
print(precos)
print("\nPrecos transposto (2 periodos x 3 produtos):")
print(precos_transposto)
print("\nTotais por periodo e loja (2x2):")
print(totais)
print("\nInterpretacao:")
print("  Periodo 1 - Loja 1: R$ " + str(round(totais[0][0], 2)))
print("  Periodo 1 - Loja 2: R$ " + str(round(totais[0][1], 2)))
print("  Periodo 2 - Loja 1: R$ " + str(round(totais[1][0], 2)))
print("  Periodo 2 - Loja 2: R$ " + str(round(totais[1][1], 2)))

print("\n" + "=" * 50)
print("Todos os exercicios concluidos com sucesso!")
print("=" * 50)