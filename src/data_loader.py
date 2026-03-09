import sqlite3
import pandas as pd

def load_data():
    conn = sqlite3.connect("data/online_shopping.db")
    query = "SELECT * FROM online_shopping"
    df = pd.read_sql(query, conn)
    conn.close()
    return df