# ⚛️ The Quantum Portfolio Project — Week 1

## Author

**Boutaina El Hourri — Qiskit Advocate**  
GitHub: `starswithboutaina`  
Date: 30 August 2026

> One project, one module a day, for seven days — a single coherent, interview-ready portfolio that grows daily and proves entanglement, phase kickback, amplitude amplification, and why over-rotation matters.

---

## Project Overview

This is the **QAI Labs Week 1 Assignment — The Quantum Portfolio Project** (7 modules, 100-point rubric + 10 bonus). Rather than three disconnected notebooks, this repo is a **single living artifact** built incrementally:

- **Days 1–4**: Core quantum algorithms — Bell state verification, reusable gate library, Deutsch-Jozsa from scratch, Grover with iteration sweep.
- **Day 5**: `WHY_IT_WORKS.md` — written synthesis connecting superposition → interference → entanglement using our own measurements as evidence.
- **Day 6**: `quantum_portfolio_master.ipynb` — one unified notebook that runs top-to-bottom in Colab, regenerating every plot.
- **Day 7**: Interview polish — `TALKING_POINTS.md` cheat sheet, `screenshots/` for every result, and this README.

All code uses **modern Qiskit 2.3.0 APIs only** (`QuantumCircuit`, `Statevector`, `AerSimulator`, `transpile`) — no deprecated `qiskit.execute` or `BasicAer` — and every simulation runs with **1024 shots** and deterministic seeds.

See also: [`TALKING_POINTS.md`](TALKING_POINTS.md) (one-page interview cheat sheet) and [`WHY_IT_WORKS.md`](WHY_IT_WORKS.md) (full synthesis + reflection).

---

## Repository Structure

```text
starswithboutaina-week1-quantum/
├── README.md
├── task1_bell_states.ipynb
├── module_gates.py
├── task2_deutsch_jozsa.ipynb
├── task3_grover.ipynb
├── WHY_IT_WORKS.md
├── quantum_portfolio_master.ipynb
├── TALKING_POINTS.md
├── requirements.txt
└── screenshots/
    ├── bell_phi_plus_histogram.png
    ├── bell_phi_minus_histogram.png
    ├── bell_psi_plus_histogram.png
    ├── bell_psi_minus_histogram.png
    ├── bell_states_combined_histograms.png
    ├── gate_playground_statevectors.txt
    ├── gate_playground_demo.png
    ├── deutsch_jozsa_constant_counts.png
    ├── deutsch_jozsa_balanced_counts.png
    ├── deutsch_jozsa_circuit_constant.png
    ├── deutsch_jozsa_circuit_balanced.png
    ├── grover_sweep_plot.png
    ├── grover_counts_iter_0.png
    ├── grover_counts_iter_1.png
    ├── grover_counts_iter_2.png
    ├── grover_counts_iter_3.png
    ├── grover_counts_iter_4.png
    ├── grover_counts_iter_5.png
    └── grover_circuit.png
```

---

## Day 1 — Bell State Verification

We construct all four maximally entangled Bell states with `H` + `CNOT` plus phase/flip corrections:

$$
\vert \Phi^+ \rangle = \frac{\vert 00 \rangle + \vert 11 \rangle}{\sqrt{2}}
$$

$$
\vert \Phi^- \rangle = \frac{\vert 00 \rangle - \vert 11 \rangle}{\sqrt{2}}
$$

$$
\vert \Psi^+ \rangle = \frac{\vert 01 \rangle + \vert 10 \rangle}{\sqrt{2}}
$$

$$
\vert \Psi^- \rangle = \frac{\vert 01 \rangle - \vert 10 \rangle}{\sqrt{2}}
$$

Each runs **1024 shots** on `AerSimulator`. Histograms confirm:

- $\Phi^{\pm}$ → only $\vert 00\rangle$ and $\vert 11\rangle$ (≈521/503) — **perfect correlation**.
- $\Psi^{\pm}$ → only $\vert 01\rangle$ and $\vert 10\rangle$ — **perfect anti-correlation**.
- The phase difference between $+$/$-$ is unobservable in the computational basis but would appear in a rotated basis — yet correlation proves entanglement.

![Bell States](screenshots/bell_states_combined_histograms.png)
*All four Bell histograms combined (1024 shots each). No product state can reproduce these joint statistics — the CNOT is the entangling operation.*

> **File:** `task1_bell_states.ipynb` — includes 2–3 sentence explanation per Bell state, MathJax, and statevector verification.

---

## Day 2 — Gate Playground

Reusable library `module_gates.py` with five functions and visual statevector prints:

- `apply_x_gate()` — bit flip
- `apply_z_gate()` — phase flip
- `apply_h_gate()` — superposition
- `apply_cnot_gate()` — controlled-X on $\vert 00\rangle,\vert 01\rangle,\vert 10\rangle,\vert 11\rangle$
- `apply_toffoli_gate()` — CCX on all 3-qubit control cases

Each uses `Statevector.from_instruction(QuantumCircuit(...))` and prints formatted kets.

```bash
python module_gates.py
```

Outputs are captured to `screenshots/gate_playground_statevectors.txt` and a circuit diagram to `screenshots/gate_playground_demo.png`:

```
--- X Gate (Bit Flip) ---
X on |0>: 1.0000|1> + ...
--- H Gate ---
H on |0>: 0.7071|0> + 0.7071|1>
--- CNOT ---
CNOT on |10>: 1.0000|11>
--- Toffoli ---
Toffoli on |110>: 1.0000|111>
...
```

---

## Day 3 — Deutsch-Jozsa From Scratch

**Setup:** $n=3$ input qubits + 1 ancilla = 4 qubits, 3 classical bits, 1024 shots.

- Ancilla initialized to $\vert -\rangle$ with $X$ then $H$.
- $H^{\otimes3}$ on inputs → uniform superposition over 8 inputs.
- Self-designed oracles:
  - **Constant**: $f(x)=0$ (identity — no operation, 0/8 inputs return 1).
  - **Balanced**: $f(x)=x_0 \oplus x_1$ (`CX q0→ancilla`, `CX q1→ancilla` — verified to return 1 for exactly 4/8 inputs: 010, 011, 100, 101).
- $H^{\otimes3}$ again → interference → measure inputs only.

$$
U_f \vert x \rangle \vert y \rangle = \vert x \rangle \vert y \oplus f(x) \rangle
$$

$$
U_f \vert x \rangle \vert - \rangle = (-1)^{f(x)} \vert x \rangle \vert - \rangle
$$

**Classification**: if $P(|000\rangle)>50\%$ → `CONSTANT`, else `BALANCED`. Printed as:

```
Constant : {'000': 1024} -> CONSTANT  Oracle Query Count: 1 (vs 5 classical queries worst-case for n=3)
Balanced : {'011': 1024} -> BALANCED  Oracle Query Count: 1 (vs 5 classical queries worst-case for n=3)
```

Why $|-\rangle$ matters: it is the eigenstate that **kicks** $f(x)$ into a phase on the input register (phase kickback). Constant $f$ → all phases equal → constructive interference at $|000\rangle$; balanced → half $+1$, half $-1$ → destructive at $|000\rangle$. Thus one quantum query extracts the global property versus $2^{n-1}+1=5$ deterministic classical queries for $n=3$ — an **exponential separation in query complexity**.

| Oracle | Counts (1024 shots) | Classified | Query count |
|--------|---------------------|------------|-------------|
| Constant $f=0$ | $\vert 000\rangle$: 1024 | CONSTANT | 1 |
| Balanced $x_0\oplus x_1$ | $\vert 011\rangle$: 1024 (0 at $\vert 000\rangle$) | BALANCED | 1 |

![DJ Constant](screenshots/deutsch_jozsa_constant_counts.png)
![DJ Balanced](screenshots/deutsch_jozsa_balanced_counts.png)
*Top: constant oracle peaks at $|000\rangle$. Bottom: balanced oracle has 0 weight at $|000\rangle$ — the discriminator.*

| Oracle circuit | Image |
|----------------|-------|
| Constant | ![c](screenshots/deutsch_jozsa_circuit_constant.png) |
| Balanced | ![b](screenshots/deutsch_jozsa_circuit_balanced.png) |

> **File:** `task2_deutsch_jozsa.ipynb`

---

## Day 4 — Grover's Search + Iteration Sweep

**Search space:** 3 qubits → $N=8$ items; **marked state** $\vert 101\rangle$ (requires mixed $X$ flips in oracle).

- Initialization: $H^{\otimes3}|000\rangle$.
- **Oracle**: $X$-flip zeros, `H`+`CCX`+`H` (multi-controlled-Z), unflip — phase-flips only $\vert 101\rangle$.
- **Diffuser**: $H^{\otimes3}X^{\otimes3}$ — MCZ — $X^{\otimes3}H^{\otimes3}$ (inversion about the mean).
- Sweep iterations $k=0…5$, each with 1024 shots; record $P(|101\rangle)$.

$$
k \approx \frac{\pi}{4}\sqrt{N}
$$

For $N=8$: $k\approx2.22$ → **optimal 2 iterations** (confirmed by sweep: 96% peak).

![Grover Sweep](screenshots/grover_sweep_plot.png)
*Grover success probability vs iteration count. Peak at $k=2$ (96%), over-rotated drop at $k=3$ (34%) and $k=4$ (1%), then oscillation at $k=5$ (58%).*

| $k$ | $P(|101\rangle)$ | Notable |
|-----|----------------|---------|
| 0 | 13% | uniform $1/8$ |
| 1 | 80% | strong amplification |
| 2 | **96%** | **optimal** |
| 3 | 34% | **over-rotated drop** — proves more ≠ better |
| 4 | 1% | near orthogonal |
| 5 | 58% | oscillatory continuation |

Individual histograms: `grover_counts_iter_0.png` … `grover_counts_iter_5.png`.

![Grover Circuit](screenshots/grover_circuit.png)
*Representative Grover circuit (1 iteration). Each additional iteration repeats oracle+diffuser.*

**Geometric intuition**: the state rotates by $2\theta\approx41.4°$ per iteration in the plane of $|\text{marked}\rangle$ vs $|\text{rest}\rangle$. The cost is therefore a rotation depth, not blind repetition — hence over-rotation hurts.

> **File:** `task3_grover.ipynb`

---

## Day 5 — Why It Works

See full explainer: [`WHY_IT_WORKS.md`](WHY_IT_WORKS.md).

Core model: **Superposition creates many paths → Entanglement gives them a joint structure that cannot be factored → Interference sculpts that structure so only the right answer survives measurement.**

> Evidence reused from our runs: Bell $00/11$-only histograms, DJ $1024$ vs $0$ at $|000\rangle$ discrimination, Grover $96\%\to34\%$ over-rotation.

### Reflection — Why Entanglement (Not Just Superposition) Is Necessary for Quantum Speedups

> Superposition alone looks like parallelism — putting a register into $(1/\sqrt{8})\sum_x|x\rangle$ seems to "try eight inputs at once." But measuring that state returns only one random $x$, giving no speedup. Our Day 1 Bell measurements make the reason concrete: the state $(|00\rangle+|11\rangle)/\sqrt{2}$ cannot be written as $(\alpha|0\rangle+\beta|1\rangle)\otimes(\gamma|0\rangle+\delta|1\rangle)$ for any single-qubit amplitudes. The two qubits are not independently in superposition; they are jointly in a correlated superposition that has no per-qubit description. It is this non-factorizability — entanglement — that lets an oracle acting on one qubit (the ancilla in Deutsch-Jozsa, the phase-flipped marked item in Grover) affect the entire register through phase kickback, and lets the subsequent Hadamards / diffuser interfere amplitudes across the $2^n$-dimensional joint space rather than $n$ separate 2-dimensional spaces. Without entanglement, the joint amplitudes would factorize, the interference pattern would factorize, and the global structure (constant vs balanced, or the location of the marked item) could not be extracted in fewer queries — a classical mixture of independent superpositions would just give independent random bits, exactly what we do not see in the Bell $00/11$-only histograms. Grover and Deutsch-Jozsa therefore do not speed up because they run in parallel, but because entanglement lets interference be structured across an exponentially large correlated state, turning many phases into one measurable bias. *(218 words)*

---

## Day 6 — Unified Notebook

`quantum_portfolio_master.ipynb` merges Days 1–5 into one pipeline:

1. Introduction
2. Day 1 Bell states (regen histograms + combined figure)
3. Day 2 Gate playground (`import module_gates`, preview text output, load `gate_playground_demo.png`)
4. Day 3 Deutsch-Jozsa (both oracles, classification, "1 vs 5" line, save circuits/counts)
5. Day 4 Grover sweep (0…5, sweep plot with optimal + over-rotation annotated)
6. Day 5 Why It Works synthesis (points to `WHY_IT_WORKS.md`)
7. Conclusions + listing of `screenshots/`

Every cell regenerates or loads artifacts and runs top-to-bottom in Colab (`Runtime → Restart and run all`).

---

## Day 7 — Interview Polish

- `screenshots/` holds **every** exported PNG/TXT referenced above (19 files), all via **relative paths** for GitHub rendering.
- `TALKING_POINTS.md` is the one-page cheat sheet: 30-second pitch, 2-minute pitch, and answers to: *What is entanglement? What does Hadamard do? What is phase kickback? Why fewer queries in Deutsch-Jozsa? What is amplitude amplification? Why does over-rotation hurt? Why is entanglement more than superposition?*
- `WHY_IT_WORKS.md` contains the interview-ready written reasoning with diagrams exported from our own notebooks.
- GitHub hygiene: public repo `starswithboutaina-week1-quantum`, clean README with name/date/how-to-run, every notebook idempotently runnable.

---

## Results Summary Table

| Experiment | Expected | Measured (1024 shots) | Verdict |
|------------|----------|-----------------------|---------|
| $\vert \Phi^+\rangle$ | 50% $\vert 00\rangle$, 50% $\vert 11\rangle$ | `00:521, 11:503` | Correlated ✓ |
| $\vert \Phi^-\rangle$ | 50% $\vert 00\rangle$, 50% $\vert 11\rangle$ | `00:521, 11:503` | Correlated ✓ |
| $\vert \Psi^+\rangle$ | 50% $\vert 01\rangle$, 50% $\vert 10\rangle$ | `01:503, 10:521` | Anti-correlated ✓ |
| $\vert \Psi^-\rangle$ | 50% $\vert 01\rangle$, 50% $\vert 10\rangle$ | `01:503, 10:521` | Anti-correlated ✓ |
| DJ constant $f=0$ | $P(\vert 000\rangle)\approx100\%$ | `000:1024` | CONSTANT (1 query) ✓ |
| DJ balanced $x_0\oplus x_1$ | $P(\vert 000\rangle)\approx0\%$ | `011:1024` (0 at 000) | BALANCED (1 vs 5) ✓ |
| Grover $k=0$ | $P(101)\approx12.5\%$ | $13\%$ | Uniform ✓ |
| Grover $k=2$ (optimal) | $\approx96\%$ | $96\%$ | Peak ✓ |
| Grover $k=3$ | Drop (over-rotation) | $34\%$ | Over-rotation ✓ |

Avoided raw ket pipes (`\vert`, `\rangle`) inside this table to keep MathJax rendering clean.

---

## How to Run

```bash
pip install -r requirements.txt
python module_gates.py
```

- Open each notebook in **Colab** → `Runtime → Restart and run all`.
- Or locally:

```bash
jupyter notebook task1_bell_states.ipynb
jupyter notebook task2_deutsch_jozsa.ipynb
jupyter notebook task3_grover.ipynb
jupyter notebook quantum_portfolio_master.ipynb
```

`requirements.txt`:

```
qiskit==2.3.0
qiskit-aer==0.17.2
numpy
matplotlib
pylatexenc
jupyter
nbformat
```

---

## Grading Rubric Mapping

| Rubric item | Points | Evidence / File |
|-------------|--------|-----------------|
| Task 1 — Bell states: histogram shows only 00/11 for Φ⁺ across 1000+ shots; 2–3 line explanation per state | 25 | `task1_bell_states.ipynb`, `screenshots/bell_*_histogram.png`, `screenshots/bell_states_combined_histograms.png` |
| Task 2 — Deutsch-Jozsa: self-designed constant + balanced oracle (3 qubits), correct classification, query count noted | 25 | `task2_deutsch_jozsa.ipynb`, `screenshots/deutsch_jozsa_*_counts.png`, `..._circuit_*.png`, "1 vs 5" print |
| Task 3 — Grover's search: working 3-qubit circuit, probability-vs-iteration plot with peak + ≥1 over-rotated point | 30 | `task3_grover.ipynb`, `screenshots/grover_sweep_plot.png`, `screenshots/grover_counts_iter_*.png`, `screenshots/grover_circuit.png` |
| GitHub hygiene: clean structure, README with name & date, every notebook runs top-to-bottom in Colab | 20 | `README.md`, `quantum_portfolio_master.ipynb`, `screenshots/`, `requirements.txt` |
| Reflection bonus (Day 5): 150–250 word explanation why entanglement—not just superposition—is necessary, using Task 1 evidence | +10 | `README.md` (218w) + `WHY_IT_WORKS.md` (218w + diagrams) |

**Total:** 100 + 10 bonus

---

## Author Links

- GitHub: `starswithboutaina`
- Project: QAI Labs Week 1 — The Quantum Portfolio Project
- Contact: Boutaina El Hourri — Qiskit Advocate

> Commit hygiene: build one module a day (`git add . && git commit -m "feat: complete Week 1 quantum portfolio" && git push`). Paste the public repo URL into the internship portal.

