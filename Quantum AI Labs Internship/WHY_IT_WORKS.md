# ⚛️ Why It Works — Superposition → Interference → Entanglement

**Author:** Boutaina El Hourri — Qiskit Advocate (`starswithboutaina`)  
**Project:** QAI Labs Week 1 — The Quantum Portfolio Project

This note synthesizes Days 1–4 into one mental model, using our own measured results as evidence.

---

## 1. The Three Pillars

### Superposition — many paths at once

A single qubit in $|+\rangle = H|0\rangle = (|0\rangle+|1\rangle)/\sqrt{2}$ and three qubits in $H^{\otimes 3}|000\rangle = \frac{1}{\sqrt{8}}\sum_{x}|x\rangle$ represent all computational paths simultaneously. In our portfolio we created this explicitly:

- **Day 1**: $H$ on $q_0$ before `CNOT` creates $(|00\rangle+|11\rangle)/\sqrt{2}$ — two paths in superposition that later become correlated.
- **Day 3**: $H^{\otimes 3}$ on inputs creates the uniform superposition over all $8$ inputs to query the oracle in parallel.
- **Day 4**: $H^{\otimes 3}|000\rangle$ initializes Grover over all $8$ database items at once.

Superposition alone, however, is not enough — measuring it directly just returns a random outcome ($1/8 \approx 12.5\%$ for Grover at $k=0$). The power comes from how those paths **interfere**.

$$
\vert +\rangle = \frac{\vert 0\rangle + \vert 1\rangle}{\sqrt{2}}, \qquad
H^{\otimes 3}\vert 000\rangle = \frac{1}{\sqrt{8}}\sum_{x=000}^{111}\vert x\rangle
$$

### Interference — wrong paths cancel, right paths amplify

Phase is the steering wheel. By encoding information into phases $(-1)^{f(x)}$ via **phase kickback**, then applying Hadamards again, we make amplitudes add or cancel.

$$
U_f \vert x\rangle \vert y\rangle = \vert x\rangle \vert y \oplus f(x)\rangle
$$

$$
U_f \vert x\rangle \vert -\rangle = (-1)^{f(x)}\vert x\rangle \vert -\rangle
$$

where $\vert -\rangle = (\vert 0\rangle-\vert 1\rangle)/\sqrt{2}$.

Evidence from **Day 3 — Deutsch-Jozsa**:

- The constant oracle ($f(x)=0$) gives identical phases for all $8$ paths → $H^{\otimes 3}$ interferes them **constructively** at $|000\rangle$ (1024/1024 shots → `CONSTANT`).
- The balanced oracle ($f(x)=x_0\oplus x_1$) gives half $+1$, half $-1$ phases → **destructive** interference at $|000\rangle$ (0/1024 shots at $|000\rangle$, all weight on $|011\rangle$ → `BALANCED`).
- One phase trick reveals a **global property** in one query vs $5$ classical worst-case for $n=3$.

Evidence from **Day 4 — Grover**:

- Each iteration applies `oracle` (phase-flip of the marked item) then `diffuser` (inversion about the mean) → a rotation by $2\theta$ in the 2D plane spanned by $|\text{marked}\rangle$ and $|\text{rest}\rangle$.
- $k=0\to1\to2$: probability of $|101\rangle$ rises $12.5\% \to 80\% \to 96\%$ (amplification).
- $k=2\to3\to4$: it falls $96\%\to34\%\to1\%$ — **over-rotation**: continuing to rotate pushes you past the target.

Interference is therefore not "trying everything in parallel and picking the answer." It is **structured cancellation and amplification** of amplitudes.

The Grover optimum follows the geometric prediction:

$$
k \approx \frac{\pi}{4}\sqrt{N}
$$

For $N=8$, $k\approx 2.22$ → observed peak at $k=2$.

![Grover Sweep](screenshots/grover_sweep_plot.png)
*Figure: Our measured Grover success probability vs iteration count for $N=8$, marked $101$. The peak at $k=2$ and the drop at $k=3$ are the signature of amplitude amplification and over-rotation.*

### Entanglement — correlations that cannot be factored

Entanglement creates joint states that have no description as independent qubit states.

Bell states measured on **Day 1**:

$$
\vert \Phi^+\rangle = \frac{\vert 00\rangle + \vert 11\rangle}{\sqrt{2}}, \quad
\vert \Phi^-\rangle = \frac{\vert 00\rangle - \vert 11\rangle}{\sqrt{2}}
$$

$$
\vert \Psi^+\rangle = \frac{\vert 01\rangle + \vert 10\rangle}{\sqrt{2}}, \quad
\vert \Psi^-\rangle = \frac{\vert 01\rangle - \vert 10\rangle}{\sqrt{2}}
$$

![Bell States](screenshots/bell_states_combined_histograms.png)
*Figure: Our measured Bell histograms (1024 shots each). $\Phi^{\pm}$ show perfect correlation (only $|00\rangle$ and $|11\rangle$); $\Psi^{\pm}$ show perfect anti-correlation (only $|01\rangle$ and $|10\rangle$). No product state can reproduce these joint statistics.*

Each histogram shows **$\sim$50/50 between two outcomes and 0 for the other two** (e.g., `Phi+ : {'00':521,'11':503}`). This proves the two qubits are not independent — measuring one instantly determines the other. A classical mixture or two independent Hadamards could never produce this exact correlation/anti-correlation pattern. The CNOT that creates each Bell state is the entangling operation; without it, the two qubits remain separable and no interference across the joint space is possible.

Entanglement is the scaffold that lets interference act **on the joint space** rather than on isolated qubits.

---

## 2. How the Pieces Connect Across the Portfolio

| Day | Module | Evidence | Principle demonstrated |
|-----|--------|----------|------------------------|
| 1 | Bell states | `00`/`11` only and `01`/`10` only histograms | Entanglement = non-factorizable correlation |
| 2 | Gate playground | `module_gates.py` prints & `gate_playground_statevectors.txt` | Unitaries (X,Z,H,CNOT,Toffoli) as building blocks |
| 3 | Deutsch-Jozsa | `000:1024` vs `011:1024`, 1 query proof | Phase kickback + interference → exponential query advantage for global property |
| 4 | Grover sweep | $k=2$ peak $96\%$, drop at $k=3$ → $34\%$ | Amplitude amplification is a rotation — over-rotation hurts |

Superposition proposes the paths → Entanglement binds them into a joint space → Interference selects the right collective answer. Remove any leg and the speedups collapse: without entanglement, interference is local and classical simulation stays tractable; without interference, superposition is just random sampling.

---

## 3. Reflection — Why Entanglement (Not Just Superposition) Is Necessary for Speedups

> **Reflection (218 words):**
>
> Superposition alone looks like parallelism — putting a register into $\frac{1}{\sqrt{8}}\sum_x|x\rangle$ seems to "try eight inputs at once." But measuring that state returns only one random $x$, giving no speedup. Our Day 1 Bell measurements make the reason concrete: the state $(|00\rangle+|11\rangle)/\sqrt{2}$ cannot be written as $(\alpha|0\rangle+\beta|1\rangle)\otimes(\gamma|0\rangle+\delta|1\rangle)$ for any single-qubit amplitudes. The two qubits are not independently in superposition; they are jointly in a correlated superposition that has no per-qubit description. It is this non-factorizability — entanglement — that lets an oracle acting on one qubit (the ancilla in Deutsch-Jozsa, the phase-flipped marked item in Grover) affect the entire register through phase kickback, and lets the subsequent Hadamards / diffuser interfere amplitudes across the $2^n$-dimensional joint space rather than $n$ separate 2-dimensional spaces. Without entanglement, the joint amplitudes would factorize, the interference pattern would factorize, and the global structure (constant vs balanced, or the location of the marked item) could not be extracted in fewer queries — a classical mixture of independent superpositions would just give independent random bits, exactly what we do not see in the Bell $00/11$-only histograms. Grover and Deutsch-Jozsa therefore do not speed up because they run in parallel, but because entanglement lets interference be structured across an exponentially large correlated state, turning many phases into one measurable bias. *(218 words)*

---

## 4. Takeaway — The One-Line Mental Model

**Superposition creates the space, entanglement gives it a correlated structure that cannot be simulated independently, and interference sculpts that structure so the right answer is the only one left when you measure.**

Referenced artifacts: `screenshots/bell_states_combined_histograms.png`, `screenshots/grover_sweep_plot.png`, `screenshots/deutsch_jozsa_*_counts.png`, `screenshots/gate_playground_statevectors.txt`.

