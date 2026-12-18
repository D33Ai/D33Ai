# Kellar A. Moore

I studied economics at UCLA and worked in investment strategy before moving into applied AI. Today I build tools with the teams who use them. In finance, I want an analyst to be able to trace a number back to its inputs. In forecasting, I want to know when a simpler model wins.

## [Gemini Deal Review](https://github.com/D33Ai/gemini-deal-review) · Google Cloud and Python

A loan can miss its covenant by $1 even when both ratios on screen read 1.25×. This synthetic loan review app uses Gemini on Vertex AI to select evidence, checks each quote against signed terms and calculates coverage in Python. The offline demo runs without cloud credentials.

[Analyst view](https://github.com/D33Ai/gemini-deal-review/blob/main/docs/alder-1280.png) · [Gemini adapter](https://github.com/D33Ai/gemini-deal-review/blob/main/deal_review/vertex.py) · [Terraform and IAM](https://github.com/D33Ai/gemini-deal-review/tree/main/infra) · [Automated evaluations](https://github.com/D33Ai/gemini-deal-review/tree/main/evals)

## [Earnings Lens](https://github.com/D33Ai/earnings-lens) · TypeScript

An AI analyst and reviewer cite passages from earnings calls. A separate valuation engine calculates discounted cash flow from explicit assumptions. An analyst can change those assumptions and replay the calculation.

**What if a paid model call succeeds and the database acknowledgment gets lost?** Two tests simulate failures on opposite sides of the database commit. One recovers the stored result without a second call. The other reports an unknown outcome and leaves the retry decision to the operator.

[Failure tests](https://github.com/D33Ai/earnings-lens/blob/4d67f28b42b7b3962b9625a65852dd0a92cd367c/tests/execution.test.mjs#L192-L217) · [Execution service](https://github.com/D33Ai/earnings-lens/blob/main/src/application/execution-service.ts) · [Design decision](https://github.com/D33Ai/earnings-lens/blob/main/docs/adr/003-durable-execution-without-automatic-retry.md) · [CI](https://github.com/D33Ai/earnings-lens/actions/workflows/ci.yml)

## [Lease evidence retrieval](https://github.com/D33Ai/lease-evidence-retrieval) · Python and SQLite

A negotiation note says 4%. The lease says 3%. Which document should the reader see? This offline example tests how permissions, amendments and search order affect the evidence returned to a reader. It includes fictional leases, a comparison across six shortlist sizes and a paraphrase the search misses.

[SQL and ranking](https://github.com/D33Ai/lease-evidence-retrieval/blob/main/retrieval.py) · [Run the comparison](https://github.com/D33Ai/lease-evidence-retrieval) · [Access tests](https://github.com/D33Ai/lease-evidence-retrieval/blob/main/test_retrieval.py)

## [Triangulating a Neural Forecast](https://github.com/D33Ai/Triangulating-a-Neural-Forecast) · Python

In a simulated tracking experiment, rerouting sensor inputs reduced mean squared error by **78.2% when the sensors swapped reliable axes**. With normal wiring, the same approach increased error by **3.2%**. Both comparisons use the same two frozen models and a baseline that reweights their predictions.

[Experiment](https://github.com/D33Ai/Triangulating-a-Neural-Forecast/blob/main/adaptive_fusion/run_experiment.py) · [Per-stream data](https://github.com/D33Ai/Triangulating-a-Neural-Forecast/blob/main/adaptive_fusion/results/fresh_stream_scores.csv) · [Predictions committed before the delay experiment](https://github.com/D33Ai/Triangulating-a-Neural-Forecast/commit/0e4286c7d313150d2f7b932b9238109fc82b08c7) · [Results](https://github.com/D33Ai/Triangulating-a-Neural-Forecast/tree/main/adaptive_fusion/sensor_delay)

## More research

- [Surf motion from a moving drone](https://github.com/D33Ai/D33Ai/tree/main/research/surf-motion) · On one ride, all 243 model settings agreed on the direction of a speed change. Only 78 picked the same half-second interval for the largest gain. [Visual replay and limitations](https://github.com/D33Ai/surf-xray-mirror)
- [Solver routing and optimization](https://github.com/D33Ai/QSP-Benchmark-Research) · [CPU benchmark](https://github.com/D33Ai/QSP-Benchmark-Research/blob/main/benchmarks/scorecard.md) and [validation results](https://github.com/D33Ai/QSP-Benchmark-Research/blob/main/research/siaars_rank_deficiency/validation_2026_12_01/README.md)
- [Wave simulations](https://github.com/D33Ai/surf-waves-breaking) · [Opposing wave collision](https://github.com/D33Ai/wave-collision-fluid-study) · [Interactive guide to AI papers](https://github.com/D33Ai/modern-ai-papers-in-3d-a-visual-guide)
