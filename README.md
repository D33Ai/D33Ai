# Kellar A. Moore | Applied AI Research
University of California, Los Angeles; BA Economics

I build AI tools with clients that create real ROI and differentiations. I build high fidelity 3d simulations to train world models on, study artificial surfing waves with 3D CFD tool. I study deep neural networks, transformers and ReLU. I research hybrid quantum and classical computing and algorithms and how they will affect multiple industries, technically and economically. I also work methods to check the answers these tools give us. These public projects include the papers, experiments, and data behind the findings. I welcome feedback, collaboration, or inquires.

## [Surf motion from a moving drone](https://github.com/D33Ai/D33Ai/tree/main/research/surf-motion)

How much of a surfer’s apparent speed comes from the drone following the ride? This single-ride methods paper explains the Roboflow tracking workflow, camera and perspective corrections, wave motion, projected joint angles and estimated deck loading. It compares 243 model settings and identifies which measurements still need independent sensor validation.

[Read the methods paper](https://github.com/D33Ai/D33Ai/tree/main/research/surf-motion) · [PDF](https://github.com/D33Ai/D33Ai/blob/main/research/surf-motion/Surf-Motion-Methods.pdf)

## [Earnings Lens | Enterprise Equity Research](https://github.com/D33Ai/earnings-lens)

I built an end-to-end equity research platform that combines earnings-call transcription, evidence-linked AI analysis, fundamental evaluation, and deterministic stock valuation. Bounded analyst and reviewer agents interpret the call; a versioned fixed-point financial engine calculates DCF values, scenarios, and sensitivity from explicit inputs.

The enterprise architecture implements **workspace isolation and role-based access, independent research approval, immutable snapshots with audit records, and durable AI execution with idempotency and result recovery**. An author cannot approve their own research, and approval is tied to the exact saved content. AI interpretations cannot silently change valuation assumptions.

**117 automated tests** exercise financial calculations, tenant isolation, approval conflicts, provider failures, duplicate requests, and architectural boundaries. The repository includes a complete synthetic company example, historical SEC-backed NVIDIA fundamentals, threat modeling, operational guidance, and automated build/security workflows. Live provider integrations require server-side configuration.

[Source and demo](https://github.com/D33Ai/earnings-lens) · [Architecture](https://github.com/D33Ai/earnings-lens/blob/main/docs/ARCHITECTURE.md) · [Methodology](https://github.com/D33Ai/earnings-lens/blob/main/docs/METHODOLOGY.md) · [Validation](https://github.com/D33Ai/earnings-lens/blob/main/docs/VALIDATION.md)

## [Triangulating a Neural Forecast](https://github.com/D33Ai/Triangulating-a-Neural-Forecast)

**Rerouting sensor inputs reduced mean squared forecast error by 78.2% when the sensors exchanged reliable axes.** In a simulated puck-tracking task, we gave two methods the same three observations and the same frozen neural networks. Across 6,144 episodes with sustained reversal, rerouting the inputs scored 0.1543 cells² versus 0.7066 for reweighting the predictions. When the wiring changed independently on each episode, carrying recent observations forward made routing less accurate.

The study also asks how a network arrived at a forecast. Across nine networks, three calibrated geometric measurements explained 76.8–93.4% of the variation in held-out predictions. In one network, two paths to the same input change credited different frames most in 57 of 254 comparable cases.

Kellar A. Moore (author), Troy Hamner (contributor), and ChatGPT (research assistant). Preprint revised December 3, 2026.

[Paper (PDF)](https://github.com/D33Ai/Triangulating-a-Neural-Forecast/blob/main/paper/Triangulating_a_Neural_Forecast.pdf) · [Code and replication guide](https://github.com/D33Ai/Triangulating-a-Neural-Forecast/tree/main/adaptive_fusion) · [Per-stream results (CSV)](https://github.com/D33Ai/Triangulating-a-Neural-Forecast/blob/main/adaptive_fusion/results/fresh_stream_scores.csv) · [Limitations](https://github.com/D33Ai/Triangulating-a-Neural-Forecast/blob/main/REVIEW_NOTES.md)

## [SIAARS | Hybrid Quantum-Classical Solver Routing](https://github.com/D33Ai/QSP-Benchmark-Research)

SIAARS examines the structure of an optimization problem, selects a solver, and returns evidence for checking its answer. In *Hidden Parity Beyond the Fano Family*, Troy Hamner and I studied whether a hidden parity rule could determine if a list of integers splits into two equal sums. The revised router matched the general-purpose solver Z3 on **all 183 test inputs** and reduced handoffs to that solver from **57 to 7**.

[Read the paper (PDF)](https://github.com/D33Ai/QSP-Benchmark-Research/blob/main/research/siaars_rank_deficiency/paper/paper.pdf) · [Solver code](https://github.com/D33Ai/QSP-Benchmark-Research/blob/main/research/siaars_rank_deficiency/experiment/solver.py) · [Validation results](https://github.com/D33Ai/QSP-Benchmark-Research/blob/main/research/siaars_rank_deficiency/validation_2026_12_01/README.md)

In a separate benchmark on the same classical CPU, the newer solver verified the global optimum on **12 of 12** cases, up from 8 of 12. Across the eight cases both versions solved correctly, the geometric mean speedup was **59.25×**.

[Benchmark scorecard](https://github.com/D33Ai/QSP-Benchmark-Research/blob/main/benchmarks/scorecard.md) · [Raw timings (JSON)](https://github.com/D33Ai/QSP-Benchmark-Research/blob/main/benchmarks/raw_results.json)
