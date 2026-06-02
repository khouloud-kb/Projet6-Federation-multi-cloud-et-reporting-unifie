import psycopg2
import requests

# Connexion à PostgreSQL Local
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    user="trino_user",
    password="Trino-123",
    database="federated_data"
)
cur = conn.cursor()

try:
    # 1. Créer table CLIENTS (depuis Supabase AWS)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS clients (
        id INT PRIMARY KEY,
        nom VARCHAR(100),
        ville VARCHAR(100),
        pays VARCHAR(100)
    )
    """)
    
    # 2. Créer table VENTES (depuis Neon Azure)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS ventes (
        id INT PRIMARY KEY,
        client_id INT,
        product_id INT,
        montant FLOAT,
        date DATE
    )
    """)
    
    # 3. Créer table CLIENTS_BACKUP (depuis TiDB GCP)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS clients_backup (
        id INT PRIMARY KEY,
        nom VARCHAR(100),
        ville VARCHAR(100),
        pays VARCHAR(100)
    )
    """)
    
    conn.commit()
    print("✅ Tables créées dans PostgreSQL Local")
    
    # 4. Injecter les données depuis Supabase (AWS)
    url = "https://tpiupiktodemnvxtbegb.supabase.co/rest/v1/clients"
    headers = {"apikey": "sb_publishable_iB5fiALmTCUGMqaICYAEGg_aozeH7YS"}
    clients = requests.get(url, headers=headers).json()
    
    cur.execute("DELETE FROM clients")
    for c in clients:
        cur.execute(
            "INSERT INTO clients (id, nom, ville, pays) VALUES (%s, %s, %s, %s)",
            (c['id'], c['nom'], c['ville'], c['pays'])
        )
    conn.commit()
    print(f"✅ {len(clients)} clients injectés (AWS Supabase)")
    
    # 5. Injecter les données depuis Neon (Azure)
    import psycopg2 as pg2
    conn_neon = pg2.connect(
        host="ep-mute-mud-apf77rjo-pooler.c-7.us-east-1.aws.neon.tech",
        port=5432,
        user="neondb_owner",
        password="npg_QZdmtxM8A1oY",
        database="neondb",
        sslmode="require"
    )
    cur_neon = conn_neon.cursor()
    cur_neon.execute("SELECT * FROM public.ventes")
    ventes = cur_neon.fetchall()
    
    cur.execute("DELETE FROM ventes")
    for v in ventes:
        cur.execute(
            "INSERT INTO ventes (id, client_id, product_id, montant, date) VALUES (%s, %s, %s, %s, %s)",
            v
        )
    conn.commit()
    conn_neon.close()
    print(f"✅ {len(ventes)} ventes injectées (Azure Neon)")
    
    # 6. Injecter les données depuis TiDB (GCP)
    import mysql.connector
    conn_tidb = mysql.connector.connect(
        host="gateway01.eu-central-1.prod.aws.tidbcloud.com",
        port=4000,
        user="vrBub9oyhC1JqSU.root",
        password="QnDpP8aQnK1m4Gsz",
        database="test"
    )
    cur_tidb = conn_tidb.cursor()
    cur_tidb.execute("SELECT * FROM clients_backup")
    clients_backup = cur_tidb.fetchall()
    
    cur.execute("DELETE FROM clients_backup")
    for cb in clients_backup:
        cur.execute(
            "INSERT INTO clients_backup (id, nom, ville, pays) VALUES (%s, %s, %s, %s)",
            cb
        )
    conn.commit()
    conn_tidb.close()
    print(f"✅ {len(clients_backup)} clients_backup injectés (GCP TiDB)")
    
    conn.close()
    print("\n✅ DONNÉES SYNCHRONISÉES DANS POSTGRESQL LOCAL!")
    
except Exception as e:
    print(f"❌ ERREUR: {e}")
