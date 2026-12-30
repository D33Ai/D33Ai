# Try the finance skills

Each example uses fictional data. Pick a question below and run its commands from a fresh directory with Git installed. After the initial download, the scripts run offline with no API keys or package installs. Each skill also works on its own if you copy its entire folder.

## Does the loan meet its coverage requirement?

[Gemini Deal Review](https://github.com/D33Ai/gemini-deal-review) · [Input example](https://github.com/D33Ai/gemini-deal-review/blob/main/skills/gemini-deal-review/assets/example.json) · [Skill instructions](https://github.com/D33Ai/gemini-deal-review/blob/main/skills/gemini-deal-review/SKILL.md)

Use Python 3.12 or newer. The offline check uses the signed status and dates supplied in the file. The full application can also use Gemini to select evidence.

```sh
git clone --depth 1 https://github.com/D33Ai/gemini-deal-review.git
python3 gemini-deal-review/skills/gemini-deal-review/scripts/review.py --demo
```

**Look for the rounding warning.** The clause requires 1.25× coverage on $800,000 of debt service. At $999,999 of income, coverage rounds to 1.25× even though the loan falls $1 short. A 5% increase in debt service widens the gap to $50,001.

> Try asking your agent “Run the loan demo. Cite the signed clause and explain why adding a dollar changes the result.”

## Which parts of the lease question can we answer?

[Lease Evidence Retrieval](https://github.com/D33Ai/lease-evidence-retrieval) · [Input example](https://github.com/D33Ai/lease-evidence-retrieval/blob/main/skills/lease-evidence-retrieval/assets/example.json) · [Skill instructions](https://github.com/D33Ai/lease-evidence-retrieval/blob/main/skills/lease-evidence-retrieval/SKILL.md)

Use Python 3.11 or newer with SQLite 3.25 or newer. The search applies the review date and the reader’s access before ranking the evidence.

```sh
git clone --depth 1 https://github.com/D33Ai/lease-evidence-retrieval.git
python3 lease-evidence-retrieval/skills/lease-evidence-retrieval/scripts/search.py --demo
```

**Look for three different outcomes.** The first quote establishes a 3% rent increase. The next covers roof repairs but leaves inspections unresolved. The last question returns no supporting excerpt in this scope.

> Try asking your agent “Run the lease demo. Give me the exact source for each answer and list what the evidence leaves open.”

## What if growth lands at the low end of guidance?

[Earnings Lens](https://github.com/D33Ai/earnings-lens) · [Input example](https://github.com/D33Ai/earnings-lens/blob/main/skills/earnings-lens/assets/example.json) · [Skill instructions](https://github.com/D33Ai/earnings-lens/blob/main/skills/earnings-lens/SKILL.md)

Use Node.js 24. The quote check and valuation run independently.

```sh
git clone --depth 1 https://github.com/D33Ai/earnings-lens.git
node earnings-lens/skills/earnings-lens/scripts/review.mjs --demo
```

**Look for two matched quotes.** Aster’s guidance spans 16% to 20%. Moving first-year growth from the midpoint to the low end lowers the model estimate from $43.04 to $42.38 per share. Matching a quote confirms the wording. A reviewer still needs to assess what it means.

> Try asking your agent “Run the earnings demo. Identify the only assumption that changed and the strongest caveat in management’s comments.”

## Use a skill in your own project

1. Inspect the skill instructions, scripts and examples in the repository you downloaded. Copy the whole `skills/<name>` folder into your agent’s skill directory. For [Codex](https://developers.openai.com/codex/skills/), a project copy of Earnings Lens should read `.agents/skills/earnings-lens/SKILL.md`, with its scripts and assets alongside it. Keep any license file with the folder.
2. Start with the fictional demo. To use your own case, copy `assets/example.json` to a private location **outside the repository**, replace the example data and follow the input rules in that skill’s instructions. Each script accepts `--input /path/to/case.json` or `--input -` for standard input in place of `--demo`.
3. Only use information you have permission to process. Local reports can include figures, terms and quotations. Keep them out of public logs, issues and commits. An agent may send what it reads to its provider. Use the standalone scripts directly for a fully local run.

The lease example relies on trusted identity and membership inputs. Anyone holding the input file can read the entire export. For shared systems, keep that file behind an authenticated service and pass only permitted results to the agent.
