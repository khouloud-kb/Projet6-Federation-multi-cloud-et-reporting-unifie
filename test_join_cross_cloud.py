import requests
import psycopg2

# 1. Récupère les clients depuis Supabase via API REST
url_supabase = "https://tpiupiktodemnvxtbegb.supabase.co/rest/v1/clients"
headers_supabase = {
    "apikey": "sb_publishable_iB5fiALmTCUGMqaICYAEGg_aozeH7YS"
}

try:
    response = requests.get(url_supabase, headers=headers_supabase)
    clients = {c['id']: c['nom'] for c in response.json()}
    print(f"✅ Clients Supabase (AWS): {clients}")
    
    # 2. Récupère les ventes depuis Neon via PostgreSQL
    conn_neon = psycopg2.connect(
        host="ep-mute-mud-apf77rjo-pooler.c-7.us-east-1.aws.neon.tech",
        port=5432,
        user="neondb_owner",
        password="npg_QZdmtxM8A1oY",
        database="neondb",
        sslmode="require"
    )
    cur = conn_neon.cursor()
    cur.execute("SELECT client_id, COUNT(*) as nb_ventes, SUM(montant) as ca FROM public.ventes GROUP BY client_id ORDER BY client_id")
    ventes = cur.fetchall()
    print(f"✅ Ventes Neon (Azure): {ventes}")
    
    # 3. JOIN en Python (cross-cloud!)
    print("\n" + "="*70)
    print("📊 JOIN FÉDÉRÉ CROSS-CLOUD (AWS Supabase × Azure Neon)")
    print("="*70)
    print(f"{'Nom Client':<25} {'Nb Ventes':<15} {'CA Total':<15}")
    print("-"*70)
    
    for client_id, nb_ventes, ca in ventes:
        nom = clients.get(client_id, "Unknown")
        print(f"{nom:<25} {nb_ventes:<15} {ca:.2f}€")
    
    conn_neon.close()
    print("="*70)
    
except Exception as e:
    print(f"❌ ERREUR: {e}")
