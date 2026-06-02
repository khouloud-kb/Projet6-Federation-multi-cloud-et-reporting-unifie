import psycopg2
import pandas as pd

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    user="trino_user",
    password="Trino-123",
    database="federated_data"
)

# Requête pour avoir les données bien structurées
df = pd.read_sql("""
SELECT 
    id,
    nom,
    ville,
    pays,
    nb_ventes,
    ca_total
FROM public.dim_clients
ORDER BY ca_total DESC
""", conn)

# Exporte en CSV
df.to_csv('C:\projet-multicloud\tableau_data.csv', index=False)

print("✅ tableau_data.csv créé avec structure correcte!")
print(df)

conn.close()
