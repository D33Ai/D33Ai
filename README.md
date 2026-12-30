# Kellar A. Moore

I’m an **applied AI engineer** with a background in investment research and portfolio management. I studied economics at UCLA and grew up surfing competitively. Today I build tools to automate financial analysis, track motion in video, simulate waves, and test forecasts.

<a href="https://github.com/D33Ai/surf-xray-mirror"><img src="https://raw.githubusercontent.com/D33Ai/surf-xray-mirror/main/surf-xray-mirror.jpg" width="29.5%" alt="Surf X-Ray Mirror comparing a rider’s cutback with pose and board tracking"></a> <a href="https://github.com/D33Ai/wave-collision-fluid-study"><img src="https://raw.githubusercontent.com/D33Ai/wave-collision-fluid-study/main/Wave-Collision-Study-Preview.png" width="68%" alt="Two simulated waves collide and send a sheet of water upward, colored by fluid speed"></a>

## Computer vision and simulation

**[Surf X-Ray Mirror](https://github.com/D33Ai/surf-xray-mirror)** · Did the surfer speed up, or did the drone move? I tracked the rider and board through a cutback and accounted for camera motion. All 243 model settings estimated a speed gain during one half-second interval. Only 78 ranked it as the biggest gain of the ride. [See the tracking study](https://github.com/D33Ai/D33Ai/tree/main/research/surf-motion).

**[Wave Collision](https://github.com/D33Ai/wave-collision-fluid-study)** · I simulated two waves meeting over a rising seabed. In the [five-second replay](https://github.com/D33Ai/wave-collision-fluid-study/blob/main/Wave-Collision-Study-HD.mp4), color shows how fast the water moves as a sheet rises between the waves and collapses.

## Forecasting

**[Triangulating a Neural Forecast](https://github.com/D33Ai/Triangulating-a-Neural-Forecast)** · In a puck simulation, one sensor tracked horizontal motion best and the other tracked vertical motion best. I swapped their strengths. Rerouting the readings before prediction cut mean squared error by **78.2%** compared with reweighting the predictions afterward. Under normal conditions, rerouting raised error by **3.2%**. [Explore the results](https://github.com/D33Ai/Triangulating-a-Neural-Forecast/blob/main/adaptive_fusion/results/summary.json).

## Workflow automation in finance and real estate

**[Gemini Deal Review](https://github.com/D33Ai/gemini-deal-review)** · Gemini finds the relevant loan clause. Python verifies the quote and runs the calculation. In one synthetic case, the tool catches a **$1 shortfall** even though both ratios round to 1.25×.

**[Lease Evidence Retrieval](https://github.com/D33Ai/lease-evidence-retrieval)** · In a search test with fictional leases, I moved permission checks ahead of ranking. The search found the right source for **9 of 10** answerable questions, up from **4 of 10** when it checked only the top result.

**[Earnings Lens](https://github.com/D33Ai/earnings-lens)** · AI agents review earnings calls and cite the passages behind their conclusions. Analysts can change assumptions and rerun the valuation in a separate TypeScript engine.

---

[Solver routing and optimization](https://github.com/D33Ai/QSP-Benchmark-Research) · [Interactive guide to AI papers](https://github.com/D33Ai/modern-ai-papers-in-3d-a-visual-guide) · [LinkedIn](https://www.linkedin.com/in/kellar-moore-b35792116/)
