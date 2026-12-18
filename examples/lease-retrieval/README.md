# Which lease clause can this reader see?

An analyst asks how much base rent increases each year. The lease says **3%**. A restricted negotiation note mentions **4%** and matches more words in the question. A search that takes the first hit and then checks permissions returns nothing. Searching only the clauses the analyst can read brings back the lease.

This experiment isolates the retrieval step of a retrieval-augmented generation (RAG) system. It uses 11 invented records, two workspaces and 14 labeled questions. Everything runs locally with Python and an in-memory SQLite database. There are no model calls or client documents.

## Run it

Use Python 3.11 or newer with SQLite 3.25 or newer. From the repository root, run

```sh
cd examples/lease-retrieval
python3 evaluate.py
python3 -m unittest -v
```

[Retrieval code](retrieval.py) · [Synthetic records](fixtures.py) · [Questions and scoring](evaluate.py) · [Tests](test_retrieval.py)

## What changed when we moved the filter?

Each method returns one source ID or abstains. Both use the same word overlap score and the same rules for access and effective dates. The global comparison runs only on the hard-coded fixtures.

| Order of operations | Correct first source | Correct abstentions |
| --- | ---: | ---: |
| Rank all records, keep one, then filter | 4/10 | 4/4 |
| Filter in SQL, then rank eligible records | 9/10 | 4/4 |

Increasing the global shortlist closed the gap on this small example.

| Candidates kept before filtering | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Correct first source out of 10 | 4 | 6 | 7 | 9 | 9 | 9 |

**Why still filter first?** A four-record shortlist worked here. Another workspace could add enough close matches to push the right clause out again. Filtering in SQL keeps those rows away from the Python ranker. One test adds 100 matching records to a separate workspace and checks that the result stays identical.

## Two places order matters

1. **Select the applicable revision.** Use current membership for the requested workspace and asset. Within that scope, take the latest version of each clause effective on or before the requested date. A restricted amendment must suppress the older wording, even when the reader cannot see the amendment.
2. **Rank only visible evidence.** Check the current role for that asset. Count distinct matching words, use the source ID to break ties and return the exact text with its effective date. No matching terms means no result.

## Where it falls short

“Can I extend my tenancy?” misses the renewal clause because the two share no search terms. The roof clause covers repairs but says nothing about inspections. Finding the expected source can still leave part of a question unanswered.

The questions were designed to expose these cases. The scores describe these fixtures only. The example assumes a trusted caller supplies the reader identity and permitted date. Anyone with direct access to the local database can read every fixture. A deployed service would need authenticated identity, a policy for historical access and an independent check of those controls. A useful next experiment would compare lexical and semantic ranking on held-out paraphrases while keeping the same access tests.

*This standalone example was created with AI coding assistance using fictional data.*
