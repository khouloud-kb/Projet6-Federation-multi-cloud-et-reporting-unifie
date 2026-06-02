import requests
import psycopg2
import mysql.connector

# 1. Récupère CLIENTS depuis Supabase (AWS)
url = "https://tpiupiktodemnvxtbegb.supabase.co/rest/v1/clients"
headers = {"apikey": "sb_publishable_iB5fiALmTCUGMqaICYAEGg_aozeH7YS"}
clients_aws = {c['id']: c for c in requests.get(url, headers=headers).json()}
print(f"✅ Clients AWS (Supabase): {len(clients_aws)}")

# 2. Récupère VENTES depuis Neon (Azure)
conn_azure = psycopg2.connect(
    host="ep-mute-mud-apf77rjo-pooler.c-7.us-east-1.aws.neon.tech",
    port=5432,
    user="neondb_owner",
    password="npg_QZdmtxM8A1oY",
    database="neondb",
    sslmode="require"
)
cur = conn_azure.cursor()
cur.execute("SELECT * FROM public.ventes")
ventes_azure = [{
    'id': row[0],
    'client_id': row[1],
    'product_id': row[2],
    'montant': row[3],
    'date': row[4]
} for row in cur.fetchall()]
print(f"✅ Ventes Azure (Neon): {len(ventes_azure)}")

# 3. Récupère CLIENTS_BACKUP depuis TiDB (GCP)
conn_gcp = mysql.connector.connect(
    host="gateway01.eu-central-1.prod.aws.tidbcloud.com",
    port=4000,
    user="vrBub9oyhC1JqSU.root",
    password="QnDpP8aQnK1m4Gsz",
    database="test"
)
cur_gcp = conn_gcp.cursor()
cur_gcp.execute("SELECT id, nom, ville, pays FROM clients_backup")
clients_gcp = {row[0]: {'nom': row[1], 'ville': row[2], 'pays': row[3]} for row in cur_gcp.fetchall()}
print(f"✅ Clients GCP (TiDB): {len(clients_gcp)}")

# 4. JOIN 3 SOURCES
print("\n" + "="*90)
print("🌍 JOIN FÉDÉRÉ 3 CLOUDS (AWS × Azure × GCP)")
print("="*90)
print(f"{'Client':<20} {'Ville (AWS)':<15} {'Pays (GCP)':<15} {'Ventes (Azure)':<20} {'CA Total':<15}")
print("-"*90)

for client_id in clients_aws:
    nom = clients_aws[client_id]['nom']
    ville = clients_aws[client_id]['ville']
    pays = clients_gcp.get(client_id, {}).get('pays', 'N/A')
    
    # Ventes pour ce client
    ventes = [v for v in ventes_azure if v['client_id'] == client_id]
    nb_ventes = len(ventes)
    ca_total = sum(v['montant'] for v in ventes)
    
    print(f"{nom:<20} {ville:<15} {pays:<15} {nb_ventes:<20} {ca_total:.2f}€")

print("="*90)
print(f"\n📊 STATISTIQUES GLOBALES:")
print(f"   Total Clients: {len(clients_aws)}")
print(f"   Total Ventes: {len(ventes_azure)}")
print(f"   CA Total: {sum(v['montant'] for v in ventes_azure):.2f}€")

conn_azure.close()
conn_gcp.close()
