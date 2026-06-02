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

cursor.execute('''
SELECT 
  c.id,
  c.nom,
  c.ville,
  c.pays,
  COUNT(v.id)::INT as nb_ventes,
  COALESCE(SUM(v.montant), 0) as ca_total_euros,
  'Multi-Cloud' as source_cloud
FROM clients c
LEFT JOIN ventes v ON c.id = v.client_id
GROUP BY c.id, c.nom, c.ville, c.pays
ORDER BY ca_total_euros DESC
''')

rows = cursor.fetchall()
columns = ['id', 'nom', 'ville', 'pays', 'nb_ventes', 'ca_total_euros', 'source_cloud']

with open(r'C:\projet-multicloud\dashboard_final.csv', 'w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerow(columns)
    writer.writerows(rows)

print('✅ CSV corrigé: dashboard_final.csv')
print(f'✅ Colonnes séparées correctement')

cursor.close()
conn.close()