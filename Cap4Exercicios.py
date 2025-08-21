import numpy as np
 #Questão 1
arr1 = np.ones(8, int)
print("Array de 1's:\n", arr1)

arr2 = np.random.randint(0, 10, 8)
print("Array aleatório:\n", arr2)

arr3 = (arr1 + arr2)
print("Array somado:\n", arr3)
total = arr3.sum()
print("Soma dos elementos:\n", total)

if total >= 40:

   arr3 = arr3.reshape(4, 2)


else:
  arr3 = arr3.reshape(2, 4)

print("Array remodelado:\n", arr3)

#--------------------------------------------------------------------
#Questão 2
pares = np.arange(0, 51, 2)
print("Números pares", pares)
pares2 = np.arange(100, 50, -2)
print("Números pares decrescentes:\n", pares2)

conc = np.concatenate([pares, pares2])
print("Valores concatenados e ordenados:\n", np.sort(conc))

#--------------------------------------------------------------------
#Questão 3

zer = np.zeros([2, 2], int)
print("Matriz original:\n", zer)

#Escolhendo uma linha e coluna aleatória

linha = np.random.randint(0, zer.shape[0])
coluna = np.random.randint(0, zer.shape[1])

zer[linha, coluna] = 1
print(f"\n Matriz com 1 adicionado na posição ({linha}, {coluna}):\n", zer)
#Solicitando a jogada
line = int(input("Escolha a linha (0 ou 1): "))
column = int(input("Escolha a coluna (0 ou 1): "))

if zer[line, column] == 0:
   print("\n Deu sorte, DESSA VEZ! ")
else:
   print("\n Morreu Explodido, GAME OVER")
