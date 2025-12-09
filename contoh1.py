#import matpotlib 
import matplotlib.pyplot as plt

#data
kategori = ["Elektronik", "Pakaian", "Makanan", "Minuman", "Buku"]
penjualan = [150, 200, 300, 250, 100]


#membuat diagram batang
plt.bar(kategori, penjualan, color=['blue', 'green', 'red', 'orange', 'purple'])
plt.title("Penjualan Produk per Kategori")
plt.xlabel("Kategori Produk")
plt.ylabel("Jumlah Penjualan")
plt.show()