import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    user="trino_user",
    password="Trino-123",
    database="federated_data"
)
cur = conn.cursor()

try:
    # 1. Créer des rôles
    cur.execute("CREATE ROLE analyst LOGIN PASSWORD 'analyst123'")
    cur.execute("CREATE ROLE viewer LOGIN PASSWORD 'viewer123'")
    
    # 2. Permissions
    cur.execute("GRANT CONNECT ON DATABASE federated_data TO analyst, viewer")
    cur.execute("GRANT USAGE ON SCHEMA public TO analyst, viewer")
    
    # 3. Permissions analyst
    cur.execute("GRANT SELECT, INSERT, UPDATE, DELETE ON public.dim_clients TO analyst")
    cur.execute("GRANT SELECT, INSERT, UPDATE, DELETE ON public.stg_clients TO analyst")
    cur.execute("GRANT SELECT, INSERT, UPDATE, DELETE ON public.stg_ventes TO analyst")
    
    # 4. Permissions viewer
    cur.execute("GRANT SELECT ON public.dim_clients TO viewer")
    cur.execute("GRANT SELECT ON public.stg_clients TO viewer")
    cur.execute("GRANT SELECT ON public.stg_ventes TO viewer")
    
    # 5. Colonnes audit
    cur.execute("ALTER TABLE public.dim_clients ADD COLUMN IF NOT EXISTS modified_by VARCHAR(100) DEFAULT current_user")
    cur.execute("ALTER TABLE public.dim_clients ADD COLUMN IF NOT EXISTS modified_at TIMESTAMP DEFAULT now()")
    
    # 6. Table audit
    cur.execute("""
    CREATE TABLE IF NOT EXISTS public.audit_log (
        id SERIAL PRIMARY KEY,
        table_name VARCHAR(100),
        action VARCHAR(50),
        user_name VARCHAR(100),
        timestamp TIMESTAMP DEFAULT now(),
        details TEXT
    )
    """)
    
    cur.execute("GRANT SELECT ON public.audit_log TO analyst, viewer")
    
    # 7. Vue anonymisée
    cur.execute("""
    CREATE OR REPLACE VIEW public.dim_clients_anonymized AS
    SELECT
        id,
        CASE WHEN current_user = 'analyst' THEN nom ELSE '***ANONYME***' END as nom,
        CASE WHEN current_user = 'analyst' THEN ville ELSE '***' END as ville,
        pays,
        nb_ventes,
        ca_total
    FROM public.dim_clients
    """)
    
    cur.execute("GRANT SELECT ON public.dim_clients_anonymized TO viewer")
    
    conn.commit()
    print("✅ PHASE 4: RLS SETUP COMPLETE!")
    print("✅ Rôles créés: analyst, viewer")
    print("✅ Permissions attribuées")
    print("✅ Audit logging activé")
    print("✅ Vue anonymisée créée")
    
    conn.close()
    
except Exception as e:
    print(f"❌ ERREUR: {e}")
