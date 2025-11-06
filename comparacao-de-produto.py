import matplotlib.pyplot as plt

produtos = ['Teclado', 'Mouse', 'Monitor', 'Webcam']
quantidades = [50, 75, 30, 60]

plt.figure(figsize=(8, 5))
plt.bar(produtos, quantidades)
plt.title('Comparação de Quantidades em Estoque por Produto')
plt.xlabel('Produto')
plt.ylabel('Quantidade')
plt.show()
