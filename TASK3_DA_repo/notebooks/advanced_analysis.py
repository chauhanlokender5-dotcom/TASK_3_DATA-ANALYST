# advanced_analysis.py - run this to reproduce advanced analyses (forecasting, clustering)
import pandas as pd
from sklearn.cluster import KMeans
from statsmodels.tsa.seasonal import seasonal_decompose

df = pd.read_csv('../dataset/sales_data.csv', parse_dates=['Order Date'])
df = df.sort_values('Order Date')

# Simple time series decomposition (monthly)
monthly = df.set_index('Order Date').resample('M')['Sales'].sum()
print('Monthly series length:', len(monthly))

# KMeans clustering on Quantity, Sales, Profit
X = df[['Quantity','Sales','Profit']].fillna(0)
kmeans = KMeans(n_clusters=4, random_state=42).fit(X)
df['cluster'] = kmeans.labels_
print(df['cluster'].value_counts())
