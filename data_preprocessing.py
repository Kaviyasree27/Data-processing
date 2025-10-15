import pandas as pd
from sklearn.preprocessing import StandardScaler


df = pd.read_csv('sample_dataset.csv')


print("Columns:", df.columns.tolist())


df['Gender'].fillna('Unknown', inplace=True)
df['Transaction Amount'].fillna(0, inplace=True)

df['Transaction Amount'] = df['Transaction Amount'].astype(float)


df.drop_duplicates(subset=['Customer ID', 'Date'], inplace=True)


scaler = StandardScaler()
df['Transaction Amount Norm'] = scaler.fit_transform(df[['Transaction Amount']])

df['High Value'] = df['Transaction Amount'] > 100


print(df[['Customer ID', 'Name', 'Transaction Amount', 'Transaction Amount Norm', 'High Value']].head())
