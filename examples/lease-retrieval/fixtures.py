"""Invented leases. Reused asset IDs and similar wording are intentional."""

import sqlite3


SCHEMA = """
CREATE TABLE membership (
    reader TEXT NOT NULL,
    workspace TEXT NOT NULL,
    asset TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('reader', 'reviewer')),
    PRIMARY KEY (reader, workspace, asset)
);

CREATE TABLE clauses (
    source TEXT PRIMARY KEY NOT NULL,
    workspace TEXT NOT NULL,
    asset TEXT NOT NULL,
    clause TEXT NOT NULL,
    effective TEXT NOT NULL,
    audience TEXT NOT NULL CHECK (audience IN ('team', 'reviewers')),
    body TEXT NOT NULL,
    UNIQUE (workspace, asset, clause, effective)
);
"""

MEMBERS = [
    ("sam", "oak", "A", "reader"),
    ("lee", "oak", "A", "reviewer"),
    ("sam", "oak", "B", "reviewer"),
    ("jo", "birch", "A", "reader"),
]

# Source ID, workspace, asset, clause, effective day, audience, exact text.
CLAUSES = [
    ("O1", "oak", "A", "renewal", "2025-01-01", "team",
     "The tenant must give written notice 90 days before expiry to renew."),
    ("O2", "oak", "A", "renewal", "2026-03-01", "team",
     "To renew, deliver notice at least 120 days before expiry."),
    ("O3", "oak", "A", "renewal", "2027-01-01", "team",
     "Written notice to renew is due 150 days before lease expiry."),
    ("O4", "oak", "A", "rent", "2025-01-01", "team",
     "Base rent increases by 3% each January."),
    ("O5", "oak", "A", "repairs", "2025-01-01", "team",
     "The owner pays for roof repairs."),
    ("O6", "oak", "A", "deposit", "2025-01-01", "team",
     "The security deposit is due at signing."),
    ("O7", "oak", "A", "deposit", "2026-05-01", "reviewers",
     "The security deposit is waived after credit review."),
    ("O8", "oak", "A", "negotiation", "2026-01-01", "reviewers",
     "Negotiation target for annual base rent increases is 4%."),
    ("B1", "oak", "B", "repairs", "2025-01-01", "team",
     "The tenant pays for roof repairs and roof inspection."),
    ("X1", "birch", "A", "renewal", "2025-01-01", "team",
     "Written notice to renew is due 60 days before lease expiry."),
    ("X2", "birch", "A", "parking", "2025-01-01", "team",
     "Parking permits cover eight vehicles."),
]


def demo_database() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA)
    with db:
        db.executemany("INSERT INTO membership VALUES (?, ?, ?, ?)", MEMBERS)
        db.executemany("INSERT INTO clauses VALUES (?, ?, ?, ?, ?, ?, ?)", CLAUSES)
    return db
