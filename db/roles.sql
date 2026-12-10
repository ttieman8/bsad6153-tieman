-- db/roles.sql
-- Dota 2 Analytics Assistant
-- Milestone 3: Read-only application access

-- NEVER PUT A PASSWORD IN THIS FILE.
-- Set passwords separately in the Supabase SQL Editor.
-- Store the connection string as APP_DATABASE_URL
-- in .env and GitHub Actions secrets.

-- Create the application role if it does not exist.
DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM pg_roles
        WHERE rolname = 'app_reader'
    ) THEN
        CREATE ROLE app_reader LOGIN;
    END IF;
END
$$;

-- Allow access to the public schema.
GRANT USAGE ON SCHEMA public TO app_reader;

-- Grant read-only access to authorized tables.
GRANT SELECT ON
    public.players,
    public.heroes,
    public.matches,
    public.match_heroes,
    public.sync_runs
TO app_reader;

-- Keep Row Level Security enabled.
ALTER TABLE public.players ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.heroes ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.matches ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.match_heroes ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.sync_runs ENABLE ROW LEVEL SECURITY;

-- Allow app_reader to read records through RLS.
DROP POLICY IF EXISTS app_reader_select_players
ON public.players;

CREATE POLICY app_reader_select_players
ON public.players
FOR SELECT TO app_reader
USING (true);

DROP POLICY IF EXISTS app_reader_select_heroes
ON public.heroes;

CREATE POLICY app_reader_select_heroes
ON public.heroes
FOR SELECT TO app_reader
USING (true);

DROP POLICY IF EXISTS app_reader_select_matches
ON public.matches;

CREATE POLICY app_reader_select_matches
ON public.matches
FOR SELECT TO app_reader
USING (true);

DROP POLICY IF EXISTS app_reader_select_match_heroes
ON public.match_heroes;

CREATE POLICY app_reader_select_match_heroes
ON public.match_heroes
FOR SELECT TO app_reader
USING (true);

DROP POLICY IF EXISTS app_reader_select_sync_runs
ON public.sync_runs;

CREATE POLICY app_reader_select_sync_runs
ON public.sync_runs
FOR SELECT TO app_reader
USING (true);

-- No INSERT, UPDATE, or DELETE privileges are granted.
-- No access to sync_state is granted here.
-- The ingestion pipeline uses DATABASE_URL.
-- The application and evaluation scripts use APP_DATABASE_URL.

-- Milestone 6:
-- The agent_writer role and agent-specific permissions
-- will be configured when the agent tables are created.
