-- db/roles.sql: who may do what in your database (Week 2, extended in Week 6).
--
-- NEVER PUT A PASSWORD IN THIS FILE. It is committed to GitHub.
-- Create each role here without a password, then set the password separately
-- in the Supabase SQL editor (and nowhere in your repository):
--
--     alter role app_reader with password '...long random password...';
--
-- Then put the role's connection string in .env as APP_DATABASE_URL.
--
-- Week 2: a read-only role for the website, chatbot, and golden-question checker.
-- create role app_reader login;
-- grant usage on schema public to app_reader;
-- grant select on <your data tables> to app_reader;
--
-- Week 3: add sync_runs to the grant above when you create it.
--
-- Week 6: the agent's own role (see the Week 6 page for the exact grants).
-- create role agent_writer login;
-- grant usage on schema public to agent_writer;
-- grant select on <your data tables>, sync_runs, agent_runs, agent_proposals to agent_writer;
-- grant insert on agent_runs, agent_proposals to agent_writer;
-- grant update on agent_runs to agent_writer;
--
-- Week 6: the one write your website may do, which covers only the review columns.
-- grant select on agent_runs, agent_proposals to app_reader;
-- grant update (status, reviewed_at, reviewer_note) on agent_proposals to app_reader;

-- Week 2: Dota 2 read-only application role
CREATE ROLE app_reader LOGIN;

GRANT USAGE ON SCHEMA public TO app_reader;

GRANT SELECT ON
    public.players,
    public.heroes,
    public.matches,
    public.match_heroes
TO app_reader;
GRANT SELECT ON public.sync_runs TO app_reader;
-- Milestone 6: Limited agent role

CREATE ROLE agent_writer LOGIN;

GRANT USAGE ON SCHEMA public TO agent_writer;

GRANT SELECT ON
    public.players,
    public.heroes,
    public.matches,
    public.match_heroes,
    public.sync_runs,
    public.agent_runs,
    public.agent_proposals
TO agent_writer;

GRANT INSERT, UPDATE
ON public.agent_runs TO agent_writer;

GRANT INSERT (run_id, content, evidence)
ON public.agent_proposals TO agent_writer;

-- Human proposal review permissions

GRANT SELECT ON
    public.agent_runs,
    public.agent_proposals
TO app_reader;

GRANT UPDATE (status, reviewed_at, reviewer_note)
ON public.agent_proposals TO app_reader;
-- Milestone 6: Row-level security policies

ALTER TABLE public.agent_runs ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.agent_proposals ENABLE ROW LEVEL SECURITY;

CREATE POLICY agent_runs_select
ON public.agent_runs
FOR SELECT TO agent_writer, app_reader
USING (true);

CREATE POLICY agent_runs_insert
ON public.agent_runs
FOR INSERT TO agent_writer
WITH CHECK (true);

CREATE POLICY agent_runs_update
ON public.agent_runs
FOR UPDATE TO agent_writer
USING (true)
WITH CHECK (true);

CREATE POLICY agent_proposals_select
ON public.agent_proposals
FOR SELECT TO agent_writer, app_reader
USING (true);

CREATE POLICY agent_proposals_insert
ON public.agent_proposals
FOR INSERT TO agent_writer
WITH CHECK (status = 'pending');

CREATE POLICY agent_proposals_review
ON public.agent_proposals
FOR UPDATE TO app_reader
USING (status = 'pending')
WITH CHECK (status IN ('accepted', 'rejected'));

-- Read-only RLS policies for agent evidence verification.

CREATE POLICY agent_writer_select_heroes
ON public.heroes
FOR SELECT TO agent_writer
USING (true);

CREATE POLICY agent_writer_select_matches
ON public.matches
FOR SELECT TO agent_writer
USING (true);

CREATE POLICY agent_writer_select_match_heroes
ON public.match_heroes
FOR SELECT TO agent_writer
USING (true);

CREATE POLICY agent_writer_select_players
ON public.players
FOR SELECT TO agent_writer
USING (true);

CREATE POLICY agent_writer_select_sync_runs
ON public.sync_runs
FOR SELECT TO agent_writer
USING (true);
