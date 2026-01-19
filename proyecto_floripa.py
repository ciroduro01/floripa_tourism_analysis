import psycopg2
import pandas as pd
import config

def cargar_datos():
    try:
        # Leer el archivo CSV que generamos antes
        df = pd.read_csv('reviews_mercado_floripa.csv')
        
        # Conectar a la base de datos
        conn = psycopg2.connect(**config.DB_CONFIG)
        cur = conn.cursor()
        
        print("Starting data load into 'floripa_reviews' table...")
        
        for index, row in df.iterrows():
            # Insertar cada reseña del CSV
            cur.execute(
                "INSERT INTO floripa_reviews (review_text) VALUES (%s)",
                (row['review_text'],)
            )
        
        # Confirmar los cambios
        conn.commit()
        print(f"¡Éxito! Se han insertado {len(df)} registros en PostgreSQL.")
        
        # Cerrar conexión
        cur.close()
        conn.close()
        
    except Exception as e:
        print(f"Error al cargar los datos: {e}")

if __name__ == "__main__":
    cargar_datos()