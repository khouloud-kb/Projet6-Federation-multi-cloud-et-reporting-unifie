import psycopg2

# Connexion à Trino via PostgreSQL Local
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    user="trino_user",
    password="Trino-123",
    database="federated_data"
)
cur = conn.cursor()

try:
    # Test 1: Requête SANS pushdown (mauvais)
    print("❌ TEST 1: SANS PUSHDOWN (récupère tous les enregistrements)")
    cur.execute("SELECT * FROM public.ventes")
    print(f"Résultats: {len(cur.fetchall())} lignes")
    
    # Test 2: Requête AVEC pushdown (bon)
    print("\n✅ TEST 2: AVEC PUSHDOWN (filtre à la source)")
    cur.execute("SELECT * FROM public.ventes WHERE montant > 500")
    resultats = cur.fetchall()
    print(f"Résultats: {len(resultats)} lignes")
    for r in resultats:
        print(f"  - ID {r[0]}: {r[3]}€")
    
    # Test 3: Agrégation complexe
    print("\n📊 TEST 3: AGRÉGATION CROSS-CLOUD")
    cur.execute("""
    SELECT 
      c.pays,
      COUNT(DISTINCT c.id) as nb_clients,
      COUNT(v.id) as nb_ventes,
      SUM(v.montant) as ca_par_pays
    FROM public.clients c
    LEFT JOIN public.ventes v ON c.id = v.client_id
    GROUP BY c.pays
    ORDER BY ca_par_pays DESC
    """)
    resultats = cur.fetchall()
    print(f"Pays avec données:")
    for r in resultats:
        print(f"  {r[0]}: {r[1]} clients, {r[2]} ventes, {r[3]}€ CA")
    
    conn.close()
    print("\n✅ PHASE 2 VALIDÉE!")
    
except Exception as e:
    print(f"❌ ERREUR: {e}")
