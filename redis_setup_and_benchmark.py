import redis
import psycopg2
import time
import json
from datetime import datetime, timedelta

print("=" * 80)
print("🚀 REDIS CACHING SETUP & BENCHMARK")
print("=" * 80)

# ============================================
# 1. CONNEXION REDIS
# ============================================

print("\n🔗 Connexion Redis...")
try:
    r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
    r.ping()
    print("✅ Redis connecté!")
except Exception as e:
    print(f"❌ Erreur Redis: {e}")
    exit(1)

# ============================================
# 2. CONFIGURATION CACHE
# ============================================

print("\n⚙️  Configuration du cache...")
TTL = 3600  # 1 heure
print(f"✅ TTL configuré: {TTL}s (1 heure)")

# ============================================
# 3. CONNEXION POSTGRESQL
# ============================================

print("\n🔗 Connexion PostgreSQL...")
try:
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        database='federated_data',
        user='trino_user',
        password='Trino-123'
    )
    cursor = conn.cursor()
    print("✅ PostgreSQL connecté!")
except Exception as e:
    print(f"❌ Erreur PostgreSQL: {e}")
    exit(1)

# ============================================
# 4. BENCHMARK QUERIES
# ============================================

print("\n" + "=" * 80)
print("📊 BENCHMARK: SANS CACHE vs AVEC CACHE")
print("=" * 80)

queries = [
    ("Query 1: Clients avec ventes", """
    SELECT c.id, c.nom, c.pays, COUNT(v.id) as ventes, SUM(v.montant) as ca
    FROM clients c
    LEFT JOIN ventes v ON c.id = v.client_id
    GROUP BY c.id, c.nom, c.pays
    """),
    
    ("Query 2: Agrégation par pays", """
    SELECT c.pays, COUNT(DISTINCT c.id) as clients, SUM(v.montant) as ca
    FROM clients c
    LEFT JOIN ventes v ON c.id = v.client_id
    GROUP BY c.pays
    """),
    
    ("Query 3: Top ventes", """
    SELECT v.id, c.nom, v.montant, c.pays
    FROM ventes v
    JOIN clients c ON v.client_id = c.id
    ORDER BY v.montant DESC
    LIMIT 10
    """)
]

results = []

for query_name, query in queries:
    print(f"\n📌 {query_name}")
    
    # Sans cache
    start = time.time()
    cursor.execute(query)
    data = cursor.fetchall()
    time_without = (time.time() - start) * 1000
    print(f"   ⏱️  SANS cache: {time_without:.2f}ms")
    
    # Avec cache (simulation)
    cache_key = f"query:{hash(query)}"
    
    # 1ère requête avec cache (cache miss)
    r.delete(cache_key)
    start = time.time()
    cursor.execute(query)
    data = cursor.fetchall()
    r.setex(cache_key, TTL, json.dumps(str(data)))
    time_with_first = (time.time() - start) * 1000
    print(f"   ⏱️  AVEC cache (1ère): {time_with_first:.2f}ms")
    
    # 2ème requête avec cache (cache hit)
    start = time.time()
    cached = r.get(cache_key)
    if cached:
        data = json.loads(cached)
    time_with_cached = (time.time() - start) * 1000
    print(f"   ⏱️  AVEC cache (hit): {time_with_cached:.2f}ms")
    
    # Calcul amélioration
    improvement = ((time_without - time_with_cached) / time_without * 100) if time_without > 0 else 0
    print(f"   📈 Amélioration: {improvement:.1f}%")
    
    results.append({
        'query': query_name,
        'without_cache_ms': round(time_without, 2),
        'with_cache_ms': round(time_with_cached, 2),
        'improvement_pct': round(improvement, 1)
    })

# ============================================
# 5. STATISTIQUES REDIS
# ============================================

print("\n" + "=" * 80)
print("📈 STATISTIQUES REDIS")
print("=" * 80)

info = r.info()
keys = r.keys("query:*")

print(f"\n✅ Memory used: {info.get('used_memory_human', 'N/A')}")
print(f"✅ Total keys: {info.get('db0', {}).get('keys', 0)}")
print(f"✅ Cached queries: {len(keys)}")
print(f"✅ Redis version: {info.get('redis_version', 'N/A')}")

# ============================================
# 6. RÉSUMÉ FINAL
# ============================================

print("\n" + "=" * 80)
print("📊 RÉSUMÉ BENCHMARK")
print("=" * 80)

total_without = sum(r['without_cache_ms'] for r in results)
total_with = sum(r['with_cache_ms'] for r in results)
global_improvement = ((total_without - total_with) / total_without * 100) if total_without > 0 else 0

print(f"\nTemps TOTAL sans cache: {total_without:.2f}ms")
print(f"Temps TOTAL avec cache: {total_with:.2f}ms")
print(f"Amélioration GLOBALE: {global_improvement:.1f}%")

print("\n✨ Redis Caching est prêt pour la production!")

cursor.close()
conn.close()