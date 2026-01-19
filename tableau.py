import psycopg2
import pandas as pd
import config

try:
    conn = psycopg2.connect(**config.DB_CONFIG)
    # Leemos la tabla completa con las categorías que ya calculamos
    df = pd.read_sql_query("SELECT review_text, category FROM floripa_reviews", conn)
    
    # Guardamos el CSV listo para Tableau
    df.to_csv('floripa_final_tableau.csv', index=False, encoding='utf-8-sig')
    print("Archivo 'floripa_final_tableau.csv' generado.")
    
    conn.close()
except Exception as e:
    print(f"Error: {e}")