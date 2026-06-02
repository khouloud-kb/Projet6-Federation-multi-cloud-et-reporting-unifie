import psycopg2

try:
    conn = psycopg2.connect(
        host="tpiupiktodemnvxtbegb.supabase.co",
        port=5432,
        user="postgres",
        password="Khouloud-1",
        database="postgres"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM public.clients")
    result = cursor.fetchone()
    print(f"SUCCESS: {result[0]} clients found")
    conn.close()
except Exception as e:
    print(f"ERROR: {e}")
