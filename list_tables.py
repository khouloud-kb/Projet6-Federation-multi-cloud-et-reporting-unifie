import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    database='federated_data',
    user='trino_user',           # ← IMPORTANT: l'utilisateur PostgreSQL
    password='Trino-123'         # ← Le password
)
cursor = conn.cursor()

# Liste les bases
cursor.execute("SELECT datname FROM pg_database WHERE datistemplate = false;")
bases = cursor.fetchall()

print("\n=== BASES DISPONIBLES ===")
for base in bases:
    print(f"  - {base[0]}")

# Connecte à federated_data et liste les tables
try:
    cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public';")
    tables = cursor.fetchall()
    
    print("\n=== TABLES DANS federated_data ===")
    for table in tables:
        print(f"  - {table[0]}")
except:
    print("\nImpossible de se connecter à federated_data")

cursor.close()
conn.close()