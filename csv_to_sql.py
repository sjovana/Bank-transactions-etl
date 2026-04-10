import pandas as pd
import sqlite3

df = pd.read_csv('mock_bank_transactions.csv')
conn = sqlite3.connect('bank.db')
df.to_sql('Transactions', conn, if_exists='replace', index=False)

conn.close()