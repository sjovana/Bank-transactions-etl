# Bank Transactions Data Pipeline

This project demonstrates a simple end-to-end data engineering pipeline for generating, loading, and analyzing banking transaction data.

## Pipeline

1. Generate synthetic banking transactions using Python  
2. Export data to CSV  
3. Load CSV into SQLite database  
4. Run analytical SQL queries  

## Tech Stack

- Python
- Pandas
- SQLite
- SQL

## Project Files

- generate_data.py – generate mock transaction data  
- csv_to_sql.py – load CSV into SQLite database  
- analysis.sql – analytical SQL queries  

## How to Run

Generate data:
python generate_data.py

Load into database:
python csv_to_sql.py

Run SQL queries from:
analysis.sql

## Example Analyses

- Total spending per user  
- Spending by category  
- Monthly transaction trends  
- Income vs expense comparison  
- Largest transactions
