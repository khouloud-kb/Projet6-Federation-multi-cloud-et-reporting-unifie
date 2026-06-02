import psycopg2
import csv

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    user="trino_user",
    password="Trino-123",
    database="federated_data"
)
cur = conn.cursor()

cur.execute("SELECT * FROM public.dim_clients")
results = cur.fetchall()

with open('C:\projet-multicloud\dim_clients.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['id', 'nom', 'ville', 'pays', 'nb_ventes', 'ca_total'])
    for row in results:
        writer.writerow(row)

print("✅ dim_clients.csv créé!")
conn.close()
