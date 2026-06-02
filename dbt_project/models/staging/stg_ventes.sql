{{ config(materialized='view') }}

SELECT
    id,
    client_id,
    montant,
    date_vente
FROM {{ source('raw', 'ventes') }}
WHERE id IS NOT NULL
