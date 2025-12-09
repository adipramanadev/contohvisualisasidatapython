#import matpolib 
import matplotlib.pyplot as plt

#data 
kategori = ["Elektronik", "Pakaian", "Makanan", "Minuman", "Buku"]
penjualan = [150, 200, 300, 250, 100]

#membuat grafik garis setiap kategori
for i in range(len(kategori)):
    plt.plot([kategori[i]], [penjualan[i]], marker='o', label=kategori[i])
plt.title("Penjualan Produk per Kategori")
plt.xlabel("Kategori Produk")
plt.ylabel("Jumlah Penjualan")
plt.legend()
plt.show()