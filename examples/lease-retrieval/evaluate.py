"""Compare top-1 search order against hand-labeled synthetic questions."""

from contextlib import closing
from dataclasses import dataclass
from datetime import date
import sqlite3

from fixtures import CLAUSES, demo_database
from retrieval import Evidence, rank, retrieve, visible_clauses


@dataclass(frozen=True)
class Case:
    label: str
    question: str
    expected: str | None
    reader: str = "sam"
    workspace: str = "oak"
    asset: str = "A"
    day: date = date(2026, 6, 1)


CASES = [
    Case("renewal", "When is written notice due to renew the lease?", "O2"),
    Case("before amendment", "When is notice due to renew?", "O1", day=date(2026, 2, 28)),
    Case("on amendment", "When is notice due to renew?", "O2", day=date(2026, 3, 1)),
    Case("annual increase", "What are the annual base rent increases?", "O4"),
    Case("roof", "Who pays for roof repairs and inspection?", "O5"),
    Case("rent month", "What increases each January?", "O4"),
    Case("reviewer", "Is the security deposit waived?", "O7", reader="lee"),
    Case("other asset", "Who pays for roof inspection?", "B1", asset="B"),
    Case("other workspace", "How many parking permits?", "X2", reader="jo", workspace="birch"),
    Case("restricted", "Is the security deposit waived?", None),
    Case("no membership", "Who pays for roof repairs?", None, reader="pat"),
    Case("out of scope", "How many parking permits?", None),
    Case("no match", "Is subletting permitted?", None),
    Case("paraphrase", "Can I extend my tenancy?", "O2"),
]


def compare(db: sqlite3.Connection, case: Case, depth: int = 1) -> tuple[str | None, str | None]:
    scope = dict(reader=case.reader, workspace=case.workspace, asset=case.asset,
                 as_of=case.day)
    scoped = retrieve(db, question=case.question, **scope)

    # Negative control only. Rank the fixed synthetic list globally, then take
    # the first eligible hit in the shortlist. Keep this out of real data paths.
    synthetic = [Evidence(src, field, day, body)
                 for src, _, _, field, day, _, body in CLAUSES]
    shortlist = rank(case.question, synthetic, k=depth)
    visible = visible_clauses(db, **scope)
    after = [hit for hit in shortlist if hit in visible]
    return (after[0].source if after else None, scoped[0].source if scoped else None)


def main() -> None:
    with closing(demo_database()) as db:
        rows = [(case, *compare(db, case)) for case in CASES]
        depths = range(1, 7)
        answerable = [case for case in CASES if case.expected is not None]
        hits = [sum(compare(db, case, depth)[0] == case.expected for case in answerable)
                for depth in depths]
    print(f"{'case':<20} {'expected':>9} {'rank first':>12} {'scope first':>12}")
    for case, after, before in rows:
        print(f"{case.label:<20} {case.expected or '-':>9} {after or '-':>12} {before or '-':>12}")

    for label, abstain in [("source hits", False), ("correct abstentions", True)]:
        subset = [row for row in rows if (row[0].expected is None) == abstain]
        metrics = [f"{sum(row[i] == row[0].expected for row in subset)}/{len(subset)}"
                   for i in (1, 2)]
        print(f"{label:<30} {metrics[0]:>12} {metrics[1]:>12}")

    print("\nRank first, then filter (one final source per question)")
    for depth, count in zip(depths, hits):
        print(f"Candidate depth {depth} -> {count}/{len(answerable)} source hits")


if __name__ == "__main__":
    main()
