#import matpolib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
#cek harga emas dunia
import yfinance as yf
import datetime
end_date = datetime.datetime.now()
start_date = end_date - datetime.timedelta(days=730)  # 2 tahun
#ambil data harga emas
gold_data = yf.download("GC=F", start=start_date, end=end_date)
#tampilkan data harga emas
print(gold_data.tail())
#visualisasi data harga emas
plt.figure(figsize=(12, 6))
plt.plot(gold_data.index, gold_data['Close'], label='Harga Penutupan Emas', color='gold')
plt.title('Pergerakan Harga Emas Dunia (1 Tahun Terakhir)')
plt.xlabel('Tanggal')
plt.ylabel('Harga Emas (USD)')
plt.legend()
plt.grid()
plt.show()