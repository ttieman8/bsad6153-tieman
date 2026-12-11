import hmac
import os
from datetime import datetime, timezone

import psycopg
import streamlit as st
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

FRESHNESS_HOURS = float(
    os.environ.get("FRESHNESS_HOURS", "24")
)
CACHE_TTL = 600

st.set_page_config(
    page_title="Dota 2 Analytics Assistant",
    page_icon="🎮",
    layout="wide"
)


# Database connection and caching
@st.cache_data(ttl=CACHE_TTL)
def run_query(sql, params=()):
    with psycopg.connect(
        os.environ["APP_DATABASE_URL"],
        connect_timeout=10
    ) as conn:
        conn.read_only = True
        with conn.cursor() as cur:
            cur.execute("SELECT current_user")
            if cur.fetchone()[0] != "app_reader":
                raise PermissionError("Unexpected database role")
            cur.execute(sql, params)
            columns = [col.name for col in cur.description]
            return pd.DataFrame(
                cur.fetchall(),
                columns=columns
            )


def safe_query(sql, params=()):
    if not os.environ.get("APP_DATABASE_URL"):
        st.warning("Database connection is not configured.")
        return None

    try:
        return run_query(sql, params)
    except Exception:
        st.warning(
            "Data is temporarily unavailable. "
            "Please try again later."
        )
        return None


# Data freshness
def freshness_banner():
    sql = """
        SELECT MAX(finished_at) AS last_sync
        FROM public.sync_runs
        WHERE status = %s
    """

    result = safe_query(sql, ("success",))

    if result is None:
        return

    if result.empty or pd.isna(result.iloc[0]["last_sync"]):
        st.warning("No successful sync could be verified.")
        return

    last_sync = result.iloc[0]["last_sync"]

    hours_old = (
        datetime.now(timezone.utc) - last_sync
    ).total_seconds() / 3600

    message = (
        f"Last successful sync: "
        f"{last_sync:%Y-%m-%d %H:%M} UTC "
        f"({hours_old:.1f} hours ago)"
    )

    if hours_old > FRESHNESS_HOURS:
        st.warning("Data may be stale. " + message)
    else:
        st.success(message)


# Password-protected assistant
def signed_in():
    if st.session_state.get("signed_in"):
        return True

    expected = os.environ.get("APP_PASSWORD", "")

    if not expected:
        st.info("Assistant sign-in is not configured yet.")
        return False

    with st.form("sign_in"):
        attempt = st.text_input(
            "Password",
            type="password"
        )

        if st.form_submit_button("Sign in"):
            if hmac.compare_digest(
                attempt.encode(),
                expected.encode()
            ):
                st.session_state["signed_in"] = True
                st.rerun()
            else:
                st.error("Incorrect password.")

    return False


# Website header
st.title("🎮 Dota 2 Analytics Assistant")

st.caption(
    "Make informed hero selection decisions "
    "using OpenDota match statistics."
)

freshness_banner()

st.divider()


# Database summary
st.header("Database Overview")

summary = safe_query("""
    SELECT
        (SELECT COUNT(*) FROM public.heroes)
            AS total_heroes,
        (SELECT COUNT(*) FROM public.matches)
            AS total_matches,
        (SELECT COUNT(*) FROM public.match_heroes)
            AS hero_appearances
""")

if summary is not None and not summary.empty:
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Heroes",
        f"{int(summary.iloc[0]['total_heroes']):,}"
    )

    col2.metric(
        "Matches",
        f"{int(summary.iloc[0]['total_matches']):,}"
    )

    col3.metric(
        "Hero Appearances",
        f"{int(summary.iloc[0]['hero_appearances']):,}"
    )


# Interactive filters
st.sidebar.header("Dashboard Filters")

minimum_appearances = st.sidebar.slider(
    "Minimum appearances",
    min_value=1,
    max_value=100,
    value=10
)

top_n = st.sidebar.selectbox(
    "Number of heroes to display",
    [5, 10, 15, 20],
    index=1
)

minimum_rank = st.sidebar.slider(
    "Minimum match rank tier",
    min_value=1,
    max_value=80,
    value=50
)


# Dashboard tabs
tab1, tab2, tab3 = st.tabs([
    "Hero Win Rates",
    "Hero Popularity",
    "Higher-Ranked Matches"
])


# View 1: Win rates
with tab1:
    st.header("Highest Hero Win Rates")

    st.write(
        "Compare observed win rates among heroes "
        "with enough recorded match appearances."
    )

    win_rates = safe_query("""
        SELECT
            h.hero_name,
            COUNT(*) AS appearances,
            ROUND(
                100.0 * AVG(
                    CASE WHEN mh.win THEN 1 ELSE 0 END
                ), 2
            ) AS win_rate
        FROM public.heroes h
        JOIN public.match_heroes mh
            ON h.hero_id = mh.hero_id
        WHERE mh.win IS NOT NULL
        GROUP BY h.hero_name
        HAVING COUNT(*) >= %s
        ORDER BY win_rate DESC, h.hero_name
        LIMIT %s
    """, (minimum_appearances, top_n))

    if win_rates is None:
        pass
    elif win_rates.empty:
        st.info("No results are available for these filters.")
    else:
        win_rates["win_rate"] = (
            win_rates["win_rate"].astype(float)
        )

        st.bar_chart(
            win_rates.set_index("hero_name")["win_rate"]
        )

        st.dataframe(
            win_rates,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Win Rates CSV",
            data=win_rates.to_csv(index=False),
            file_name="hero_win_rates.csv",
            mime="text/csv",
            key="download_win_rates"
        )

    st.caption(
        "Win rates exclude unknown match outcomes. "
        "Small samples may produce misleading percentages."
    )


# View 2: Hero popularity
with tab2:
    st.header("Most Popular Heroes")

    st.write(
        "See which heroes appear most often "
        "in the available match data."
    )

    popularity = safe_query("""
        SELECT
            h.hero_name,
            COUNT(*) AS appearances
        FROM public.heroes h
        JOIN public.match_heroes mh
            ON h.hero_id = mh.hero_id
        GROUP BY h.hero_name
        HAVING COUNT(*) >= %s
        ORDER BY appearances DESC, h.hero_name
        LIMIT %s
    """, (minimum_appearances, top_n))

    if popularity is None:
        pass
    elif popularity.empty:
        st.info("No results are available for these filters.")
    else:
        st.bar_chart(
            popularity.set_index("hero_name")["appearances"]
        )

        st.dataframe(
            popularity,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Popularity CSV",
            data=popularity.to_csv(index=False),
            file_name="hero_popularity.csv",
            mime="text/csv",
            key="download_popularity"
        )

    st.caption(
        "Popularity measures recorded appearances, "
        "not necessarily overall Dota 2 popularity."
    )


# View 3: Higher-ranked matches
with tab3:
    st.header("Heroes in Higher-Ranked Matches")

    st.write(
        "Explore heroes appearing in matches "
        "at or above the selected average rank tier."
    )

    ranked = safe_query("""
        SELECT
            h.hero_name,
            COUNT(*) AS appearances,
            ROUND(
                AVG(m.avg_rank_tier), 2
            ) AS average_rank
        FROM public.heroes h
        JOIN public.match_heroes mh
            ON h.hero_id = mh.hero_id
        JOIN public.matches m
            ON mh.match_id = m.match_id
        WHERE m.avg_rank_tier >= %s
        GROUP BY h.hero_name
        HAVING COUNT(*) >= %s
        ORDER BY appearances DESC, h.hero_name
        LIMIT %s
    """, (
        minimum_rank,
        minimum_appearances,
        top_n
    ))

    if ranked is None:
        pass
    elif ranked.empty:
        st.info("No results are available for these filters.")
    else:
        st.bar_chart(
            ranked.set_index("hero_name")["appearances"]
        )

        st.dataframe(
            ranked,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Ranked Statistics CSV",
            data=ranked.to_csv(index=False),
            file_name="ranked_hero_statistics.csv",
            mime="text/csv",
            key="download_ranked"
        )

    st.caption(
        "Average rank tier describes the match, "
        "not an individual player's rank."
    )


# Assistant section
st.divider()
st.header("AI Assistant")

if signed_in():
    from chatbot import (
        ask,
        MAX_SESSION_MESSAGES,
        MAX_QUESTION_LENGTH
    )

    st.caption(
        "Ask questions about recorded Dota 2 statistics. "
        "Answers use read-only database tools."
    )

    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = []

    if "chat_count" not in st.session_state:
        st.session_state["chat_count"] = 0

    remaining = max(
        0,
        MAX_SESSION_MESSAGES - st.session_state["chat_count"]
    )

    st.caption(f"Questions remaining this session: {remaining}")

    for entry in st.session_state["chat_history"]:
        with st.chat_message("user"):
            st.write(entry["question"])

        with st.chat_message("assistant"):
            result = entry["result"]
            st.markdown(result["answer"])

            with st.expander("View evidence and execution trace"):
                st.write("Model:", result["model"])
                st.write("Status:", result["status"])
                st.write("Input tokens:", result["input_tokens"])
                st.write("Output tokens:", result["output_tokens"])
                st.write("Cost (USD):", result["cost"])
                st.write(
                    "Response time (seconds):",
                    result["response_time"]
                )
                st.json(result["trace"])

    if remaining > 0:
        with st.form("chatbot_question", clear_on_submit=True):
            question = st.text_area(
                "Ask a Dota 2 question",
                max_chars=MAX_QUESTION_LENGTH,
                placeholder="What is Pudge's recorded win rate?"
            )

            submitted = st.form_submit_button("Ask assistant")

        if submitted and question.strip():
            st.session_state["chat_count"] += 1

            with st.spinner("Checking database evidence..."):
                result = ask(question)

            st.session_state["chat_history"].append({
                "question": question,
                "result": result
            })

            st.rerun()

    else:
        st.warning("Session question limit reached.")

    if st.button("Clear conversation"):
        st.session_state["chat_history"] = []
        st.rerun()

    if st.button("Sign out"):
        st.session_state["signed_in"] = False
        st.session_state["chat_history"] = []
        st.rerun()


# About section
with st.expander("About this website"):
    st.markdown("""
    **Dota 2 Analytics Assistant**

    Developed by Tyler Tieman for BSAD 6153
    at Newman University.

    **Data source:** [OpenDota](https://www.opendota.com/)

    **Database:** Supabase PostgreSQL

    **Data updates:** Automatic GitHub Actions sync.

    **Caching:** Query results are cached for 10 minutes
    to reduce database traffic.

    **CSV downloads:** Users can download filtered results
    from all three dashboard views for future reference
    and decision documentation.

    **Limitations:** The statistics represent the available
    database sample, which may be incomplete. Results may
    not represent the current patch or all Dota 2 matches.

    This website provides informational decision support.
    It does not guarantee wins or automatically perform
    gameplay actions.

    Render's free hosting tier may sleep when idle.
    The first visit may take about a minute.
    """)
