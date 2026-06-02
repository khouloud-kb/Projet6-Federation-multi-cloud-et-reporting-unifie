{{ config(materialized='view') }}
SELECT id, nom, ville, pays FROM {{ source('raw', 'clients') }} WHERE id IS NOT NULL