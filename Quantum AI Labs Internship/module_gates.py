"""
Day 2 — Gate Playground Module
QAI Labs Week 1 Quantum Portfolio Project

Reusable gate library with Statevector visualization.
Author: Boutaina El Hourri — Qiskit Advocate
GitHub: starswithboutaina
"""

import os
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import numpy as np

# Ensure screenshots directory exists
os.makedirs("screenshots", exist_ok=True)


def format_statevector(sv: Statevector, use_unicode: bool = True) -> str:
    """Format a Statevector as a readable string with ket notation."""
    terms = []
    ket_start = "|" if use_unicode else "|"
    ket_end = "⟩" if use_unicode else ">"
    for i, amp in enumerate(sv.data):
        if abs(amp) > 1e-10:
            basis = format(i, f'0{sv.num_qubits}b')
            # Format amplitude nicely
            if abs(amp.imag) < 1e-10:
                amp_str = f"{amp.real:.4f}"
            elif abs(amp.real) < 1e-10:
                amp_str = f"{amp.imag:.4f}j"
            else:
                amp_str = f"{amp.real:.4f} + {amp.imag:.4f}j"
            terms.append(f"{amp_str}{ket_start}{basis}{ket_end}")
    return " + ".join(terms) if terms else "0"


def apply_x_gate(initial_state: str = "0") -> Statevector:
    """
    Apply X gate (bit flip) to a single qubit.
    
    Args:
        initial_state: '0' or '1' for |0⟩ or |1⟩
    
    Returns:
        Statevector after applying X gate
    """
    qc = QuantumCircuit(1)
    if initial_state == "1":
        qc.x(0)  # Prepare |1⟩
    qc.x(0)  # Apply X gate
    return Statevector.from_instruction(qc)


def apply_z_gate(initial_state: str = "0") -> Statevector:
    """
    Apply Z gate (phase flip) to a single qubit.
    
    Args:
        initial_state: '0' or '1' for |0⟩ or |1⟩
    
    Returns:
        Statevector after applying Z gate
    """
    qc = QuantumCircuit(1)
    if initial_state == "1":
        qc.x(0)  # Prepare |1⟩
    qc.z(0)  # Apply Z gate
    return Statevector.from_instruction(qc)


def apply_h_gate(initial_state: str = "0") -> Statevector:
    """
    Apply H gate (Hadamard) to a single qubit.
    
    Args:
        initial_state: '0' or '1' for |0⟩ or |1⟩
    
    Returns:
        Statevector after applying H gate
    """
    qc = QuantumCircuit(1)
    if initial_state == "1":
        qc.x(0)  # Prepare |1⟩
    qc.h(0)  # Apply H gate
    return Statevector.from_instruction(qc)


def apply_cnot_gate(control_state: str = "0", target_state: str = "0") -> Statevector:
    """
    Apply CNOT gate to two qubits.
    
    Args:
        control_state: '0' or '1' for control qubit
        target_state: '0' or '1' for target qubit
    
    Returns:
        Statevector after applying CNOT gate
    """
    qc = QuantumCircuit(2)
    if control_state == "1":
        qc.x(0)
    if target_state == "1":
        qc.x(1)
    qc.cx(0, 1)  # CNOT: control=q0, target=q1
    return Statevector.from_instruction(qc)


def apply_toffoli_gate(c1_state: str = "0", c2_state: str = "0", target_state: str = "0") -> Statevector:
    """
    Apply Toffoli (CCX) gate to three qubits.
    
    Args:
        c1_state: '0' or '1' for first control qubit
        c2_state: '0' or '1' for second control qubit
        target_state: '0' or '1' for target qubit
    
    Returns:
        Statevector after applying Toffoli gate
    """
    qc = QuantumCircuit(3)
    if c1_state == "1":
        qc.x(0)
    if c2_state == "1":
        qc.x(1)
    if target_state == "1":
        qc.x(2)
    qc.ccx(0, 1, 2)  # Toffoli: controls=q0,q1, target=q2
    return Statevector.from_instruction(qc)


def print_gate_demo(gate_name: str, initial: str, result: Statevector):
    """Print a formatted gate demonstration."""
    try:
        print(f"{gate_name} on |{initial}>:")
        print(f"  Result: {format_statevector(result, use_unicode=False)}")
    except UnicodeEncodeError:
        print(f"{gate_name} on |{initial}>:")
        print(f"  Result: {format_statevector(result, use_unicode=False)}")
    print()


def main():
    print("=" * 70)
    print("DAY 2 — GATE PLAYGROUND MODULE")
    print("QAI Labs Week 1 Quantum Portfolio")
    print("=" * 70)
    print()
    
    output_lines = []
    output_lines.append("=" * 70)
    output_lines.append("DAY 2 — GATE PLAYGROUND MODULE")
    output_lines.append("QAI Labs Week 1 Quantum Portfolio")
    output_lines.append("=" * 70)
    output_lines.append("")
    
    # X Gate demonstrations
    print("--- X Gate (Bit Flip) ---")
    output_lines.append("--- X Gate (Bit Flip) ---")
    for init in ["0", "1"]:
        sv = apply_x_gate(init)
        print_gate_demo("X", init, sv)
        output_lines.append(f"X on |{init}>: {format_statevector(sv, use_unicode=False)}")
    print()
    output_lines.append("")
    
    # Z Gate demonstrations
    print("--- Z Gate (Phase Flip) ---")
    output_lines.append("--- Z Gate (Phase Flip) ---")
    for init in ["0", "1"]:
        sv = apply_z_gate(init)
        print_gate_demo("Z", init, sv)
        output_lines.append(f"Z on |{init}>: {format_statevector(sv, use_unicode=False)}")
    print()
    output_lines.append("")
    
    # H Gate demonstrations
    print("--- H Gate (Hadamard/Superposition) ---")
    output_lines.append("--- H Gate (Hadamard/Superposition) ---")
    for init in ["0", "1"]:
        sv = apply_h_gate(init)
        print_gate_demo("H", init, sv)
        output_lines.append(f"H on |{init}>: {format_statevector(sv, use_unicode=False)}")
    print()
    output_lines.append("")
    
    # CNOT Gate demonstrations
    print("--- CNOT Gate (Controlled-X) ---")
    output_lines.append("--- CNOT Gate (Controlled-X) ---")
    for c in ["0", "1"]:
        for t in ["0", "1"]:
            sv = apply_cnot_gate(c, t)
            print_gate_demo(f"CNOT", f"{c}{t}", sv)
            output_lines.append(f"CNOT on |{c}{t}>: {format_statevector(sv, use_unicode=False)}")
    print()
    output_lines.append("")
    
    # Toffoli Gate demonstrations
    print("--- Toffoli Gate (CCX) ---")
    output_lines.append("--- Toffoli Gate (CCX) ---")
    # Only show cases where controls are both 1 (where Toffoli acts non-trivially)
    for c1 in ["0", "1"]:
        for c2 in ["0", "1"]:
            for t in ["0", "1"]:
                sv = apply_toffoli_gate(c1, c2, t)
                print_gate_demo(f"Toffoli", f"{c1}{c2}{t}", sv)
                output_lines.append(f"Toffoli on |{c1}{c2}{t}>: {format_statevector(sv, use_unicode=False)}")
    print()
    output_lines.append("")
    
    # Save text output to screenshots
    output_path = "screenshots/gate_playground_statevectors.txt"
    with open(output_path, "w") as f:
        f.write("\n".join(output_lines))
    print(f"Saved text output to: {output_path}")
    
    # Try to create a simple circuit diagram visualization
    try:
        from qiskit.visualization import circuit_drawer
        import matplotlib.pyplot as plt
        
        # Create a demo circuit showing all gates
        demo_qc = QuantumCircuit(3, 3)
        demo_qc.h(0)
        demo_qc.x(1)
        demo_qc.cx(0, 1)
        demo_qc.ccx(0, 1, 2)
        demo_qc.measure_all()
        
        fig = circuit_drawer(demo_qc, output='mpl', style='clifford', fold=25)
        fig.savefig("screenshots/gate_playground_demo.png", dpi=150, bbox_inches='tight')
        plt.close(fig)
        print("Saved circuit diagram to: screenshots/gate_playground_demo.png")
    except Exception as e:
        print(f"Could not generate circuit diagram (optional): {e}")
        # Save text version as fallback
        demo_qc = QuantumCircuit(3, 3)
        demo_qc.h(0)
        demo_qc.x(1)
        demo_qc.cx(0, 1)
        demo_qc.ccx(0, 1, 2)
        demo_qc.measure_all()
        with open("screenshots/gate_playground_demo.txt", "w") as f:
            f.write(demo_qc.draw(output='text'))
        print("Saved text circuit diagram to: screenshots/gate_playground_demo.txt")
    
    print("\n" + "=" * 70)
    print("Gate Playground Module Complete!")
    print("=" * 70)


if __name__ == "__main__":
    main()