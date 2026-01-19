from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
import time
import pandas as pd
import config

# Pulling the path from config.py instead of hardcoding it
ruta_driver = config.DRIVER_PATH

edge_options = Options()
edge_options.add_argument("--start-maximized")

service = Service(executable_path=ruta_driver)
driver = webdriver.Edge(service=service, options=edge_options)

try:
    url = "https://www.google.com/maps/search/Mercado+Público+de+Florianópolis"
    driver.get(url)
    
    print("Por favor, espera a que las reseñas sean visibles en el navegador...")
    time.sleep(12) # Tiempo de sobra para que cargue el panel
    
    # 1. Intentamos hacer clic en Opiniones (si no se ha hecho)
    try:
        btn = driver.find_element(By.XPATH, "//button[contains(., 'Opiniones') or contains(., 'Resenhas')]")
        driver.execute_script("arguments[0].click();", btn)
        time.sleep(5)
    except:
        print("Ya estamos en la pestaña de opiniones o el botón cambió.")

    # 2. CAPTURA DIRECTA: Extraemos lo que haya en pantalla
    print("Extrayendo reseñas visibles...")
    elementos = driver.find_elements(By.CLASS_NAME, "wiI7pd")
    
    lista_reviews = [e.text for e in elementos if e.text]
    
    if len(lista_reviews) > 0:
        # 3. GENERAR EL CSV
        df = pd.DataFrame(lista_reviews, columns=['review_text'])
        df.to_csv('reviews_mercado_floripa.csv', index=False, encoding='utf-8-sig')
        
        print(f"¡Éxito! Se generó el archivo con {len(df)} reseñas.")
        print(f"Ubicación: C:\\Users\\8ciro\\OneDrive\\Documentos\\Proyecto_Floripa\\reviews_mercado_floripa.csv")
    else:
        print("No se encontraron textos. Google cambió la clase 'wiI7pd' de nuevo.")

except Exception as e:
    print(f"Error inesperado: {e}")

finally:
    driver.quit()