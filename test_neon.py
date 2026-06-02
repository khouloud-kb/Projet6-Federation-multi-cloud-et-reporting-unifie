import psycopg2

try:
    conn = psycopg2.connect(
        host="ep-mute-mud-apf77rjo-pooler.c-7.us-east-1.aws.neon.tech",
        port=5432,
        user="neondb_owner",
        password="npg_QZdmtxM8A1oY",
        database="neondb",
        sslmode="require"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM public.ventes LIMIT 5")
    result = cursor.fetchall()
    print(f"SUCCESS: {len(result)} ventes found")
    for row in result:
        print(row)
    conn.close()
except Exception as e:
    print(f"ERROR: {e}")
