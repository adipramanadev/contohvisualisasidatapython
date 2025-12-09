#import seaborn 
import seaborn as sns
import matplotlib.pyplot as plt

#data
kategori = ["Elektronik", "Pakaian", "Makanan", "Minuman",
            "Buku"]
penjualan = [150, 200, 300, 250, 100]

#membuat diagram pie
plt.figure(figsize=(8, 8))
plt.pie(penjualan, labels=kategori, autopct='%1.1f%%', startangle=140, colors=sns.color_palette("pastel"))
plt.title("Distribusi Penjualan Produk per Kategori")
plt.show()