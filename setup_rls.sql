-- PHASE 4: ROW-LEVEL SECURITY

-- 1. Créer des rôles
CREATE ROLE analyst LOGIN PASSWORD 'analyst123';
CREATE ROLE viewer LOGIN PASSWORD 'viewer123';

-- 2. Donner les permissions
GRANT CONNECT ON DATABASE federated_data TO analyst, viewer;
GRANT USAGE ON SCHEMA public TO analyst, viewer;

-- 3. Permissions pour analyst (accès complet)
GRANT SELECT, INSERT, UPDATE, DELETE ON public.dim_clients TO analyst;
GRANT SELECT, INSERT, UPDATE, DELETE ON public.stg_clients TO analyst;
GRANT SELECT, INSERT, UPDATE, DELETE ON public.stg_ventes TO analyst;

-- 4. Permissions pour viewer (lecture seule)
GRANT SELECT ON public.dim_clients TO viewer;
GRANT SELECT ON public.stg_clients TO viewer;
GRANT SELECT ON public.stg_ventes TO viewer;

-- 5. Créer une colonne audit
ALTER TABLE public.dim_clients ADD COLUMN IF NOT EXISTS modified_by VARCHAR(100) DEFAULT current_user;
ALTER TABLE public.dim_clients ADD COLUMN IF NOT EXISTS modified_at TIMESTAMP DEFAULT now();

-- 6. Table audit_log
CREATE TABLE IF NOT EXISTS public.audit_log (
    id SERIAL PRIMARY KEY,
    table_name VARCHAR(100),
    action VARCHAR(50),
    user_name VARCHAR(100),
    timestamp TIMESTAMP DEFAULT now(),
    details TEXT
);

GRANT SELECT ON public.audit_log TO analyst, viewer;

-- 7. Vue anonymisée
CREATE OR REPLACE VIEW public.dim_clients_anonymized AS
SELECT
    id,
    CASE WHEN current_user = 'analyst' THEN nom ELSE '***ANONYME***' END as nom,
    CASE WHEN current_user = 'analyst' THEN ville ELSE '***' END as ville,
    pays,
    nb_ventes,
    ca_total
FROM public.dim_clients;

GRANT SELECT ON public.dim_clients_anonymized TO viewer;

SELECT 'RLS Setup Complete!' as status;