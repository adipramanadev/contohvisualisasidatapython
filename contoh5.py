import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Daftar saham Indonesia (top 5 bluechip)
saham_indonesia = {
    'BBCA.JK': 'Bank BCA',
    'TLKM.JK': 'Telkom',
    'ASII.JK': 'Astra International',
    'BBRI.JK': 'Bank BRI',
    'BMRI.JK': 'Bank Mandiri'
}

# Ambil data harga saham
print("Mengambil data saham Indonesia...")
data_saham = []

for ticker, nama in saham_indonesia.items():
    stock = yf.Ticker(ticker)
    info = stock.info
    
    data_saham.append({
        'Nama': nama,
        'Ticker': ticker,
        'Harga': info.get('currentPrice', 0),
        'Market Cap': info.get('marketCap', 0)
    })

# Konversi ke DataFrame
df = pd.DataFrame(data_saham)

# Visualisasi 1: Bar Chart - Harga Saham
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
sns.barplot(data=df, x='Nama', y='Harga', palette='viridis')
plt.title('Harga Saham Indonesia (Top 5 Bluechip)')
plt.xlabel('Nama Perusahaan')
plt.ylabel('Harga (IDR)')
plt.xticks(rotation=45, ha='right')

# Visualisasi 2: Bar Chart - Market Cap
plt.subplot(1, 2, 2)
sns.barplot(data=df, x='Nama', y='Market Cap', palette='coolwarm')
plt.title('Market Capitalization')
plt.xlabel('Nama Perusahaan')
plt.ylabel('Market Cap (IDR)')
plt.xticks(rotation=45, ha='right')

plt.tight_layout()
plt.show()

# Tampilkan data di console
print("\nData Saham Indonesia:")
print(df.to_string(index=False))
