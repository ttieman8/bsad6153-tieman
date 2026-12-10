CREATE TABLE public.players (
    account_id BIGINT PRIMARY KEY,
    personaname TEXT,
    first_seen_at TIMESTAMPTZ DEFAULT NOW(),
    last_updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE public.heroes (
    hero_id INTEGER PRIMARY KEY,
    hero_name TEXT NOT NULL UNIQUE,
    first_seen_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    last_updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE public.matches (
    match_id BIGINT PRIMARY KEY,
    match_seq_num BIGINT UNIQUE,
    start_time TIMESTAMPTZ NOT NULL,
    duration INTEGER NOT NULL CHECK (duration >= 0),
    lobby_type INTEGER,
    game_mode INTEGER,
    avg_rank_tier INTEGER CHECK (avg_rank_tier BETWEEN 1 AND 80),
    radiant_win BOOLEAN NOT NULL,
    first_seen_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    last_updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE public.match_heroes (
    match_hero_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    match_id BIGINT NOT NULL REFERENCES public.matches(match_id),
    hero_id INTEGER NOT NULL REFERENCES public.heroes(hero_id),
    win BOOLEAN,
    first_seen_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    last_updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (match_id, hero_id)
);
CREATE TABLE IF NOT EXISTS public.sync_runs (
    run_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    finished_at TIMESTAMPTZ,
    status TEXT NOT NULL CHECK (
        status IN ('success', 'partial', 'failed')
    ),
    records_fetched INTEGER NOT NULL DEFAULT 0,
    records_inserted INTEGER NOT NULL DEFAULT 0,
    records_updated INTEGER NOT NULL DEFAULT 0,
    error_message TEXT,
    trigger TEXT NOT NULL CHECK (
        trigger IN ('schedule', 'manual')
    )
);
-- Milestone 6: Agent tables

CREATE TABLE IF NOT EXISTS public.agent_runs (
    run_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    finished_at TIMESTAMPTZ,
    status TEXT NOT NULL DEFAULT 'running'
        CHECK (status IN (
            'running', 'success', 'declined',
            'failed', 'limit'
        )),
    goal TEXT NOT NULL,
    steps JSONB NOT NULL DEFAULT '[]'::jsonb,
    tokens_in INTEGER NOT NULL DEFAULT 0
        CHECK (tokens_in >= 0),
    tokens_out INTEGER NOT NULL DEFAULT 0
        CHECK (tokens_out >= 0),
    cost_usd NUMERIC(12,6) NOT NULL DEFAULT 0
        CHECK (cost_usd >= 0)
);

CREATE TABLE IF NOT EXISTS public.agent_proposals (
    proposal_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    run_id BIGINT NOT NULL
        REFERENCES public.agent_runs(run_id),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    content TEXT NOT NULL,
    evidence JSONB NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending'
        CHECK (status IN (
            'pending', 'accepted', 'rejected'
        )),
    reviewed_at TIMESTAMPTZ,
    reviewer_note TEXT
);
