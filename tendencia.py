import matplotlib.pyplot as plt

dias = [1, 2, 3, 4, 5, 6, 7]
estoque_diario = [100, 95, 110, 105, 120, 115, 130]

plt.figure(figsize=(8, 5))
plt.plot(dias, estoque_diario, marker='o', label='Quantidade em Estoque')
plt.title('Tendência de Estoque Diário')
plt.xlabel('Dia da Semana')
plt.ylabel('Quantidade em Estoque')
plt.legend()
plt.grid(True)
plt.show()