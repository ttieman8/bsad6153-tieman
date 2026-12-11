import os
import json

import psycopg
from psycopg.types.json import Jsonb
from dotenv import load_dotenv

load_dotenv()

EVIDENCE_TABLES = {
    "hero_id": ("heroes", "hero_id"),
    "run_id": ("sync_runs", "run_id"),
    "first_match_id": ("matches", "match_id"),
    "last_match_id": ("matches", "match_id"),
    "match_id": ("matches", "match_id"),
}


def agent_connection():
    return psycopg.connect(
        os.environ["AGENT_DATABASE_URL"],
        connect_timeout=5,
        options="-c statement_timeout=5000"
    )


def collect_evidence(trace):
    evidence = []

    for entry in trace:
        if entry.get("error"):
            continue

        for record in entry.get("records", []):
            for key in EVIDENCE_TABLES:
                value = record.get(key)

                if type(value) is int:
                    item = {
                        "type": key,
                        "id": value,
                        "tool": entry["tool"]
                    }

                    if item not in evidence:
                        evidence.append(item)

    return evidence


def verify_evidence(conn, evidence, trace):
    if not isinstance(evidence, list):
        raise ValueError("Evidence must be a list.")

    if not evidence or len(evidence) > 200:
        raise ValueError("Invalid evidence count.")

    allowed = collect_evidence(trace)

    for item in evidence:
        if not isinstance(item, dict):
            raise ValueError("Invalid evidence format.")

        if item not in allowed:
            raise ValueError(
                "Evidence was not returned by an approved tool."
            )

        key = item.get("type")
        record_id = item.get("id")

        if key not in EVIDENCE_TABLES:
            raise ValueError("Unsupported evidence type.")

        if type(record_id) is not int or record_id <= 0:
            raise ValueError("Invalid evidence ID.")

        table, column = EVIDENCE_TABLES[key]

        row = conn.execute(
            f"SELECT 1 FROM public.{table} "
            f"WHERE {column} = %s",
            (record_id,)
        ).fetchone()

        if row is None:
            raise ValueError(
                "Evidence record does not exist."
            )

    if not any(
        item["type"] == "hero_id"
        for item in evidence
    ):
        raise ValueError("Hero evidence is required.")

    return True


def save_proposal(run_id, content, evidence, trace):
    if not isinstance(content, str):
        raise ValueError("Proposal must be text.")

    content = content.strip()

    if not content or len(content) > 6000:
        raise ValueError("Invalid proposal length.")

    with agent_connection() as conn:
        verify_evidence(conn, evidence, trace)

        payload = {
            "records": evidence,
            "tool_calls": json.loads(
                json.dumps(trace, default=str)
            )
        }

        row = conn.execute("""
            INSERT INTO public.agent_proposals
                (run_id, content, evidence)
            VALUES (%s, %s, %s)
            RETURNING proposal_id, status
        """, (
            run_id,
            content,
            Jsonb(payload)
        )).fetchone()

        if row[1] != "pending":
            raise ValueError("Proposal must be pending.")

        return {
            "proposal_id": row[0],
            "status": row[1]
        }
