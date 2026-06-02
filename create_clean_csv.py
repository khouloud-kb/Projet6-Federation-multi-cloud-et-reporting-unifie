import psycopg2
import csv

DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'federated_data',
    'user': 'trino_user',
    'password': 'Trino-123'
}

conn = psycopg2.connect(**DB_CONFIG)
cursor = conn.cursor()

# Requête: Joint les 3 sources!
cursor.execute("""
SELECT 
  c.id,
  c.nom,
  c.ville,
  c.pays,
  COUNT(v.id) as nb_ventes,
  COALESCE(SUM(v.montant), 0) as ca_total_euros
FROM clients c
LEFT JOIN ventes v ON c.id = v.client_id
GROUP BY c.id, c.nom, c.ville, c.pays
ORDER BY ca_total_euros DESC
""")

rows = cursor.fetchall()

# Sauvegarder avec colonnes VRAIMENT séparées
with open(r'C:\projet-multicloud\tableau_clean.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    # Headers
    writer.writerow(['id', 'nom', 'ville', 'pays', 'nb_ventes', 'ca_total_euros'])
    # Data
    writer.writerows(rows)

print("✅ CSV propre créé: tableau_clean.csv")
print(f"✅ {len(rows)} lignes")

cursor.close()
conn.close()