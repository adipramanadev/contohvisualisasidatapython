import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

#data
kategori = ["Elektronik", "Pakaian", "Makanan", "Minuman", "Buku"]
penjualan = [150, 200, 300, 250, 100]
data = pd.DataFrame({
    'Kategori': kategori,
    'Penjualan': penjualan
})
#membuat heatmap
# Reshape data untuk heatmap (1 baris per kategori)
data_matrix = data.set_index('Kategori')
plt.figure(figsize=(10, 6))
sns.heatmap(data_matrix, annot=True, fmt="d", cmap="YlGnBu")
plt.title("Heatmap Penjualan Produk per Kategori")
plt.xlabel("Jumlah Penjualan")
plt.ylabel("Kategori Produk")
plt.show()

