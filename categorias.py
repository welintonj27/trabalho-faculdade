import matplotlib.pyplot as plt

categorias = ['Eletrônicos', 'Vestuário', 'Alimentos']
valores = [15000, 8000, 5000]

plt.figure(figsize=(7, 7))
plt.pie(valores, labels=categorias, autopct='%1.1f%%', startangle=90)
plt.title('Proporção do Valor Total de Estoque por Categoria')
plt.legend(categorias, title="Categorias", loc="upper right")
plt.show()