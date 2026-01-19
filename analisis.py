import psycopg2
import config

def categorizar_datos():
    try:
        # 1. Conexión a PostgreSQL
        conn = psycopg2.connect(**config.DB_CONFIG)
        cur = conn.cursor()

        # 2. Obtener todas las reseñas
        cur.execute("SELECT id, review_text FROM floripa_reviews;")
        filas = cur.fetchall()

        print(f"Iniciando categorización de {len(filas)} registros...")

        for id_review, texto in filas:
            t = texto.lower()
            categoria = "General / Otros"
            
            # 3. Lógica de clasificación por palabras clave
            # Basado en los temas detectados en la extracción:
            if any(w in t for w in ["comida", "plato", "mariscos", "gastronomía", "bebida", "pescaderías", "peces", "comer"]):
                categoria = "Gastronomía"
            elif any(w in t for w in ["precio", "barato", "caro", "estacionar", "multas", "económicas", "compra", "ventas"]):
                categoria = "Logística y Precios"
            elif any(w in t for w in ["puente", "hermoso", "música", "turístico", "caminata", "pintoresco", "revelion", "fiesta"]):
                categoria = "Turismo y Cultura"

            # 4. Actualizar la base de datos
            cur.execute(
                "UPDATE floripa_reviews SET category = %s WHERE id = %s",
                (categoria, id_review)
            )

        # 5. Confirmar y cerrar
        conn.commit()
        print("Proceso completado. La tabla ha sido categorizada.")
        
        cur.close()
        conn.close()

    except Exception as e:
        print(f"Error durante el análisis: {e}")

if __name__ == "__main__":
    categorizar_datos()