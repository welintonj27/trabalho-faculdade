import matplotlib.pyplot as plt

precos = [50, 120, 300, 80, 20]
estoque = [80, 25, 10, 70, 150]

plt.figure(figsize=(8, 5))
plt.scatter(precos, estoque, marker='o')
plt.title('Relação entre Preço Unitário e Quantidade em Estoque')
plt.xlabel('Preço Unitário (R$)')
plt.ylabel('Quantidade em Estoque')
plt.grid(True)
plt.show()