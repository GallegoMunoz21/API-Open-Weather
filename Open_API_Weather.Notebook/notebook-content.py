# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "08e4e515-0596-4a6b-aa64-dab2c831efc9",
# META       "default_lakehouse_name": "Lk_Bronce",
# META       "default_lakehouse_workspace_id": "9d586b5b-d42b-4eaa-b6cb-7b0010cf81a8",
# META       "known_lakehouses": [
# META         {
# META           "id": "08e4e515-0596-4a6b-aa64-dab2c831efc9"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

import datetime
import requests
import time
from pyspark.sql.types import *


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

API_KEY = "82667709d0d19d53a509356e055cb470"
ciudades_mundo = [
    # --- LATINOAMÉRICA (20) ---
    {"ciudad": "Ciudad de Mexico", "lat": 19.4326, "lon": -99.1332, "region": "Latam"},
    {"ciudad": "Sao Paulo", "lat": -23.5505, "lon": -46.6333, "region": "Latam"},
    {"ciudad": "Buenos Aires", "lat": -34.6037, "lon": -58.3816, "region": "Latam"},
    {"ciudad": "Bogota", "lat": 4.7110, "lon": -74.0721, "region": "Latam"},
    {"ciudad": "Lima", "lat": -12.0464, "lon": -77.0428, "region": "Latam"},
    {"ciudad": "Santiago", "lat": -33.4489, "lon": -70.6693, "region": "Latam"},
    {"ciudad": "Caracas", "lat": 10.4806, "lon": -66.8983, "region": "Latam"},
    {"ciudad": "Quito", "lat": -0.1807, "lon": -78.4678, "region": "Latam"},
    {"ciudad": "Guayaquil", "lat": -2.1708, "lon": -79.9224, "region": "Latam"},
    {"ciudad": "Medellin", "lat": 6.2442, "lon": -75.5812, "region": "Latam"},
    {"ciudad": "Cali", "lat": 3.4516, "lon": -76.5320, "region": "Latam"},
    {"ciudad": "Panama", "lat": 8.9833, "lon": -79.5167, "region": "Latam"},
    {"ciudad": "San Jose", "lat": 9.9281, "lon": -84.0907, "region": "Latam"},
    {"ciudad": "Santo Domingo", "lat": 18.4861, "lon": -69.9312, "region": "Latam"},
    {"ciudad": "Guatemala", "lat": 14.6349, "lon": -90.5069, "region": "Latam"},
    {"ciudad": "Rio de Janeiro", "lat": -22.9068, "lon": -43.1729, "region": "Latam"},
    {"ciudad": "Monterrey", "lat": 25.6866, "lon": -100.3161, "region": "Latam"},
    {"ciudad": "Montevideo", "lat": -34.9011, "lon": -56.1645, "region": "Latam"},
    {"ciudad": "Asuncion", "lat": -25.2637, "lon": -57.5759, "region": "Latam"},
    {"ciudad": "La Paz", "lat": -16.4897, "lon": -68.1193, "region": "Latam"},

    # --- USA (10) ---
    {"ciudad": "New York", "lat": 40.7128, "lon": -74.0060, "region": "USA"},
    {"ciudad": "Los Angeles", "lat": 34.0522, "lon": -118.2437, "region": "USA"},
    {"ciudad": "Chicago", "lat": 41.8781, "lon": -87.6298, "region": "USA"},
    {"ciudad": "Miami", "lat": 25.7617, "lon": -80.1918, "region": "USA"},
    {"ciudad": "Houston", "lat": 29.7604, "lon": -95.3698, "region": "USA"},
    {"ciudad": "Washington DC", "lat": 38.9072, "lon": -77.0369, "region": "USA"},
    {"ciudad": "San Francisco", "lat": 37.7749, "lon": -122.4194, "region": "USA"},
    {"ciudad": "Boston", "lat": 42.3601, "lon": -71.0589, "region": "USA"},
    {"ciudad": "Dallas", "lat": 32.7767, "lon": -96.7970, "region": "USA"},
    {"ciudad": "Seattle", "lat": 47.6062, "lon": -122.3321, "region": "USA"},

    # --- EUROPA (10) ---
    {"ciudad": "Madrid", "lat": 40.4168, "lon": -3.7038, "region": "Europa"},
    {"ciudad": "Paris", "lat": 48.8566, "lon": 2.3522, "region": "Europa"},
    {"ciudad": "London", "lat": 51.5074, "lon": -0.1278, "region": "Europa"},
    {"ciudad": "Berlin", "lat": 52.5200, "lon": 13.4050, "region": "Europa"},
    {"ciudad": "Rome", "lat": 41.9028, "lon": 12.4964, "region": "Europa"},
    {"ciudad": "Amsterdam", "lat": 52.3676, "lon": 4.9041, "region": "Europa"},
    {"ciudad": "Brussels", "lat": 50.8503, "lon": 4.3517, "region": "Europa"},
    {"ciudad": "Lisbon", "lat": 38.7223, "lon": -9.1393, "region": "Europa"},
    {"ciudad": "Vienna", "lat": 48.2082, "lon": 16.3738, "region": "Europa"},
    {"ciudad": "Athens", "lat": 37.9838, "lon": 23.7275, "region": "Europa"}
]
registros = []
print(f"Iniciando descarga para {len(ciudades_mundo)} ciudades...")


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

for item in ciudades_mundo:
    # Usamos el endpoint que confirmamos que funciona (Current Weather)
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={item['lat']}&lon={item['lon']}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            registros.append((
                item['ciudad'],
                item['region'],
                float(data['main']['temp']),
                int(data['main']['humidity']),
                data['weather'][0]['description'],
                datetime.datetime.now()
            ))
            print(f"✅ OK: {item['ciudad']} ({item['region']})")
        else:
            print(f"❌ Error en {item['ciudad']}: {response.status_code}")
    except Exception as e:
        print(f"❌ Fallo de conexión en {item['ciudad']}: {e}")
    
    # Pausa de seguridad para evitar bloqueos
    time.sleep(0.2)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Definir esquema para la tabla de Spark
schema = StructType([
    StructField("ciudad", StringType(), True),
    StructField("region", StringType(), True),
    StructField("temperatura", DoubleType(), True),
    StructField("humedad", IntegerType(), True),
    StructField("descripcion", StringType(), True),
    StructField("fecha_registro", TimestampType(), True)
])


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Crear DataFrame y guardar en Lakehouse
if registros:
    df_clima = spark.createDataFrame(registros, schema)
    # Guardamos con 'append' para ir acumulando historial cada vez que corras el notebook
    df_clima.write.format("delta").mode("append").saveAsTable("global_weather_data")
    print(f"\n🚀 ¡Éxito! Se han guardado {len(registros)} nuevas filas en la tabla 'global_weather_data'.")


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
