# 🎤 Talking Points — One-Page Interview Cheat Sheet

**Boutaina El Hourri — Qiskit Advocate (`starswithboutaina`) — Week 1 Quantum Portfolio**

---

## 30-Second Pitch

> I'm Boutaina, Qiskit Advocate. In one week I built a coherent 7-module quantum portfolio: I verified all four Bell states, built a reusable gate library, implemented Deutsch-Jozsa and Grover from scratch with self-designed oracles, synthesized why interference—not just parallelism—gives speedups, and integrated everything into one notebook that runs top-to-bottom in Colab. The repo is `starswithboutaina-week1-quantum` and every histogram was generated with 1024 shots on AerSimulator using modern Qiskit 2.3.0 APIs.

## 2-Minute Pitch

> **Day 1 — Bell states**: I constructed $|\Phi^{\pm}\rangle$ and $|\Psi^{\pm}\rangle$, each with H+CNOT plus Z/X, ran 1024 shots, and got perfect $00/11$ and $01/10$ correlations — proof of entanglement. **Day 2 — Gate playground**: `module_gates.py` with `apply_x/z/h/cnot/toffoli` and statevector prints, run as `python module_gates.py`. **Day 3 — Deutsch-Jozsa** ($n=3$): ancilla $|-\rangle$, $H^{\otimes3}$, my own constant $f=0$ and balanced $f=x_0\oplus x_1$ oracles (balanced gives 1 for 4/8 inputs), one query, classification by $P(|000\rangle)>50\%$ → CONSTANT else BALANCED, with "1 vs 5 classical worst-case" printed. The key was phase kickback $U_f|x\rangle|-\rangle=(-1)^{f(x)}|x\rangle|-\rangle$ and interference. **Day 4 — Grover** ($N=8$, marked $101$): oracle+diffuser sweep $k=0…5$ at 1024 shots shows $12\%\to80\%\to96\%$ peak at $k\approx\frac{\pi}{4}\sqrt{8}\approx2$ then over-rotation $34\%\to1\%$ — plus the sweep plot. **Day 5–7**: `WHY_IT_WORKS.md` connects superposition→entanglement→interference with my own plots, the unified `quantum_portfolio_master.ipynb`, and interview polish including this cheat sheet.

---

## Q&A

### What is entanglement?
A joint state that cannot be factored into per-qubit states. Example: $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt{2}$. My Bell histograms show only `00` and `11` ($\approx$521/503 at 1024 shots) — measuring one qubit instantly determines the other. No independent Hadamards can produce this anti/correlation pattern without a CNOT.

### What does Hadamard do?
Creates superposition and, used twice, enables interference. $H|0\rangle=(|0\rangle+|1\rangle)/\sqrt{2}$, $H|1\rangle=(|0\rangle-|1\rangle)/\sqrt{2}$. In DJ and Grover, $H^{\otimes n}$ spreads, then after phase kickback $H^{\otimes n}$ recombines phases so global properties bias the measurement.

### What is phase kickback?
When ancilla is $|-\rangle$, the oracle $U_f|x\rangle|y\rangle=|x\rangle|y\oplus f(x)\rangle$ leaves $|-\rangle$ unchanged but tags $|x\rangle$ with $(-1)^{f(x)}$:
$$U_f|x\rangle|-\rangle=(-1)^{f(x)}|x\rangle|-\rangle.$$
The phase moves to the input register — that is kickback. Interference then reads the pattern of phases.

### Why does Deutsch-Jozsa use fewer queries?
It extracts a global property (parity of phases) by interference in one query. Constant $f$ → all phases equal → constructive at $|000\rangle$ (1024/1024). Balanced $f$ → half $+1$, half $-1$ → destructive at $|000\rangle$ (0/1024). Deterministically, a classical adversary needs $2^{n-1}+1=5$ queries for $n=3$ to be certain; the quantum circuit does it in 1.

### What is amplitude amplification?
Grover's oracle phase-flips the marked state, diffuser reflects about the mean. In the 2D plane of $|\text{marked}\rangle$ vs $|\text{rest}\rangle$, each iteration rotates by $2\theta\approx41.4°$ ($N=8$) toward the target, boosting $P(\text{marked})$ from $12.5\%$ to $\approx96\%$ at $k=2$.

### Why does over-rotation hurt Grover?
Rotation continues past the target. After the optimal $k\approx\frac{\pi}{4}\sqrt{N}\approx2$, further iterations rotate away: $k=3$ dropped to $34\%$, $k=4$ to $1\%$ in our sweep. More is not better — it is a precise geometric stop.

### Why entanglement is more than superposition?
Superposition on $n$ independent qubits gives a product state whose measurement factorizes to $n$ random bits. Entanglement (via CNOT/Toffoli) creates a $2^n$-dimensional joint amplitude that does not factorize — Bell states prove no per-qubit description matches. Only then can phase kickback correlate all $2^n$ paths and interference amplify a global answer; otherwise it is just local randomness classically simulable.

---

## Numbers to quote
- Shots: 1024 everywhere. Arithmetic: 1024 is $2^{10}$, power of two, standard Aer default.
- DJ: constant → `000:1024`, balanced $x_0\oplus x_1$ → `011:1024`, threshold `P(000)>50\%`.
- Grover $N=8$, marked $101$, sweep: $k=0:13\%,1:80\%,2:96\%(\text{opt}),3:34\%(\text{drop}),4:1\%,5:58\%$.

## Files to point to
- `task1_bell_states.ipynb` → Bell histograms
- `module_gates.py` → `python module_gates.py`
- `task2_deutsch_jozsa.ipynb` → custom oracles, "1 vs 5" line
- `task3_grover.ipynb` → `grover_sweep_plot.png` + 6 per-k histograms
- `WHY_IT_WORKS.md` → 218-word reflection + model
- `quantum_portfolio_master.ipynb` → single-run integration
- `TALKING_POINTS.md` → this sheet
