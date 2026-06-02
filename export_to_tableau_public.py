import psycopg2
import csv
import os

# ✅ CONFIG CORRIGÉE (matches docker-compose.yml)
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'federated_data',  # ← Changé de local_db
    'user': 'trino_user',           # ← Changé de postgres
    'password': 'Trino-123'         # ← Changé de postgres
}

print("=" * 80)
print("📊 EXPORT CSV POUR TABLEAU PUBLIC")
print("=" * 80)

try:
    print("\n🔗 Connexion PostgreSQL...")
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()
    print("✅ Connecté!")
    
    print("\n📊 Exécution requête...")
    query = """
    SELECT 
      c.id,
      c.nom,
      c.ville,
      c.pays,
      COALESCE(COUNT(v.id), 0)::INT as nb_ventes,
      COALESCE(SUM(v.montant), 0)::DECIMAL(10,2) as ca_total_euros
    FROM clients c
    LEFT JOIN ventes v ON c.id = v.client_id
    GROUP BY c.id, c.nom, c.ville, c.pays
    ORDER BY ca_total_euros DESC
    """
    
    cursor.execute(query)
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]
    
    print(f"✅ {len(rows)} lignes retournées")
    
    print("\n📋 Données:")
    for row in rows:
        print(f"   {row}")
    
    output_dir = r'C:\projet-multicloud'
    os.makedirs(output_dir, exist_ok=True)
    csv_file = os.path.join(output_dir, 'tableau_clients.csv')
    
    print(f"\n💾 Sauvegarde CSV...")
    with open(csv_file, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(rows)
    
    print(f"✅ CSV créé: {csv_file}")
    
    ca_total = sum(row[5] for row in rows)
    nb_ventes = sum(row[4] for row in rows)
    
    print(f"\n📈 KPIs FINAUX:")
    print(f"   CA Total: {ca_total:,.2f}€")
    print(f"   Nb Clients: {len(rows)}")
    print(f"   Nb Ventes: {int(nb_ventes)}")
    
    print(f"\n✨ Export terminé avec succès!")
    print(f"\n👉 PROCHAINE ÉTAPE:")
    print(f"   1. Va sur: https://public.tableau.com")
    print(f"   2. Crée un compte")
    print(f"   3. Importe: {csv_file}")
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"\n❌ ERREUR: {e}")
    print(f"\n💡 Solutions:")
    print(f"   1. Vérifier PostgreSQL: docker ps")
    print(f"   2. Vérifier config: user=trino_user, password=Trino-123")
    print(f"   3. Redémarrer: docker-compose restart postgres-local")