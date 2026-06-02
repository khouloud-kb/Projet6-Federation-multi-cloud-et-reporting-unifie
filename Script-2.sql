SELECT
  c.nom,
  COUNT(v.id) as nb_ventes,
  SUM(v.montant) as ca_total
FROM "postgres_local"."public"."clients" c
LEFT JOIN "postgres_local"."public"."ventes" v ON c.id = v.client_id
GROUP BY c.nom
ORDER BY ca_total DESC