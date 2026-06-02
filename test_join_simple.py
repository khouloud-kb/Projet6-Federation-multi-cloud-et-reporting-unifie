import psycopg2

# Connexion à Supabase (source 1)
conn_supabase = psycopg2.connect(
    host="tpiupiktodemnvxtbegb.supabase.co",
    port=5432,
    user="postgres",
    password="Khouloud-1",
    database="postgres"
)

# Connexion à Neon (source 2)
conn_neon = psycopg2.connect(
    host="ep-mute-mud-apf77rjo-pooler.c-7.us-east-1.aws.neon.tech",
    port=5432,
    user="neondb_owner",
    password="npg_QZdmtxM8A1oY",
    database="neondb",
    sslmode="require"
)

try:
    # Récupère les clients de Supabase
    cur1 = conn_supabase.cursor()
    cur1.execute("SELECT id, nom FROM public.clients")
    clients = {row[0]: row[1] for row in cur1.fetchall()}
    print(f"✅ Clients Supabase: {clients}")
    
    # Récupère les ventes de Neon
    cur2 = conn_neon.cursor()
    cur2.execute("SELECT client_id, COUNT(*) as nb_ventes, SUM(montant) as ca FROM public.ventes GROUP BY client_id")
    ventes = cur2.fetchall()
    print(f"✅ Ventes Neon: {ventes}")
    
    # JOIN en Python (simulation du JOIN cross-cloud)
    print("\n📊 JOIN CROSS-CLOUD (Supabase × Neon):")
    print("=" * 60)
    print(f"{'Nom Client':<20} {'Nb Ventes':<15} {'CA Total':<15}")
    print("=" * 60)
    
    for client_id, nb_ventes, ca in ventes:
        nom = clients.get(client_id, "Unknown")
        print(f"{nom:<20} {nb_ventes:<15} {ca:.2f}€")
    
    conn_supabase.close()
    conn_neon.close()
    
except Exception as e:
    print(f"❌ ERREUR: {e}")
