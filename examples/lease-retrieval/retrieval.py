"""Search lease clauses visible to one authenticated reader in a single asset."""

from dataclasses import dataclass
from datetime import date
import re
import sqlite3


@dataclass(frozen=True)
class Evidence:
    source: str
    clause: str
    effective: str
    quote: str


# Scope the revision history first. Select the effective revision BEFORE
# checking visibility so a restricted amendment cannot revive an old clause.
CURRENT_EVIDENCE = """
WITH revisions AS (
    SELECT c.source, c.clause, c.effective, c.body, c.audience, m.role,
           row_number() OVER (
               PARTITION BY c.clause ORDER BY c.effective DESC
           ) AS revision_rank
    FROM clauses AS c
    JOIN membership AS m
      ON m.workspace = c.workspace AND m.asset = c.asset
    WHERE m.reader = ? AND m.workspace = ? AND m.asset = ?
      AND c.effective <= ?
)
SELECT source, clause, effective, body
FROM revisions
WHERE revision_rank = 1
  AND (audience = 'team' OR (audience = 'reviewers' AND role = 'reviewer'))
"""

STOP_WORDS = frozenset("a an and are do does for how in is of on the to what when who".split())


def terms(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.casefold())) - STOP_WORDS


def rank(question: str, candidates: list[Evidence], k: int) -> list[Evidence]:
    """Score distinct overlapping terms. Use stable source IDs to break ties."""
    if type(k) is not int or not 1 <= k <= 10:
        raise ValueError("k must be an integer between 1 and 10")
    query = terms(question)
    scores = [(len(query & terms(row.quote)), row) for row in candidates]
    scores.sort(key=lambda pair: (-pair[0], pair[1].source))
    return [row for score, row in scores[:k] if score > 0]


def visible_clauses(
    db: sqlite3.Connection, *, reader: str, workspace: str, asset: str, as_of: date,
) -> list[Evidence]:
    """The caller supplies a trusted identity. Roles are read on every call."""
    if type(as_of) is not date:
        raise TypeError("as_of must be a calendar date")
    params = (reader, workspace, asset, as_of.isoformat())
    return [Evidence(*row) for row in db.execute(CURRENT_EVIDENCE, params)]


def retrieve(
    db: sqlite3.Connection, *, reader: str, workspace: str, asset: str,
    as_of: date, question: str, k: int = 1,
) -> list[Evidence]:
    """Return candidate excerpts, with no authority to answer or execute text."""
    candidates = visible_clauses(db, reader=reader, workspace=workspace, asset=asset, as_of=as_of)
    return rank(question, candidates, k)
