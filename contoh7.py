#import numpy, pandas, seaborn, matplotlib
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import datetime
import yfinance as yf

#data dari saham BBCA.JK (Bank BCA)
end_date = datetime.datetime.now()
start_date = end_date - datetime.timedelta(days=365)  # 1 tahun
bbca_data = yf.download("BBCA.JK", start=start_date, end=end_date)
print(bbca_data.tail())
#visualisasi data harga saham BBCA.JK
plt.figure(figsize=(12, 6))
plt.plot(bbca_data.index, bbca_data['Close'], label='Harga Penutupan BBCA.JK', color='blue')
plt.title('Pergerakan Harga Saham BBCA.JK (1 Tahun Terakhir)')
plt.xlabel('Tanggal')
plt.ylabel('Harga Saham (IDR)')
plt.legend()
plt.grid()
plt.show()