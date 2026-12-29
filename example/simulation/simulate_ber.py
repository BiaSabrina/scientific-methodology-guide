"""How many bits are enough? Simulation behind the example paper.

Compares two rules for stopping a Monte Carlo simulation of the bit error
rate (BER) of BPSK over an AWGN channel:
  * fixed bits:   always simulate N bits
  * fixed errors: simulate until K bit errors are found

Run:  python simulate_ber.py
Needs: numpy, scipy, matplotlib. Takes about two minutes.
Writes two PDF figures and one CSV file next to the script.
"""

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.special import erfc

SEED = 2026
RUNS = 4000                    # independent repetitions of each estimate
EBN0_DB = [0, 2, 4, 6, 8]      # signal quality, in dB
N_BITS = 100_000               # budget of the fixed-bits rule
K_ERRORS = 100                 # target of the fixed-errors rule
K_SWEEP = [10, 30, 100, 300]   # targets tested at EBN0_SWEEP
EBN0_SWEEP = 6
BLOCK = 200_000
OUT = Path(__file__).resolve().parent


def theory(ebn0_db):
    """Exact BER of BPSK over AWGN."""
    return 0.5 * erfc(np.sqrt(10 ** (ebn0_db / 10)))


def bit_errors(n, ebn0_db, rng):
    """Send n random BPSK symbols and return True where the receiver is wrong."""
    bits = rng.integers(0, 2, n, dtype=np.int8)
    noise_std = np.sqrt(1 / (2 * 10 ** (ebn0_db / 10)))
    received = (1 - 2 * bits) + noise_std * rng.standard_normal(n)
    return (received < 0) != (bits == 1)


def fixed_bits(ebn0_db, rng):
    """Estimate the BER with exactly N_BITS bits."""
    return bit_errors(N_BITS, ebn0_db, rng).mean(), N_BITS


def fixed_errors(k, ebn0_db, rng):
    """Estimate the BER by stopping at the k-th error."""
    block = int(min(BLOCK, max(1000, 1.2 * k / theory(ebn0_db))))
    errors = bits = 0
    while True:
        where = np.flatnonzero(bit_errors(block, ebn0_db, rng))
        if errors + where.size >= k:
            bits += int(where[k - errors - 1]) + 1
            return k / bits, bits
        errors += where.size
        bits += block


def summarize(rule, ebn0_db, rng):
    """Return the relative RMS error (%) and the mean number of bits."""
    est, bits = np.array([rule(ebn0_db, rng) for _ in range(RUNS)]).T
    p = theory(ebn0_db)
    return 100 * np.sqrt(np.mean((est / p - 1) ** 2)), bits.mean()


def style(ax, xlabel, ylabel):
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(True, which="major", linestyle="--", linewidth=0.5, alpha=0.4)
    ax.legend(frameon=False)


def main():
    rng = np.random.default_rng(SEED)
    plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "stix",
                         "font.serif": ["Times New Roman", "Times", "STIXGeneral"],
                         "font.size": 9, "legend.fontsize": 8, "pdf.fonttype": 42})
    rows = []
    for snr in EBN0_DB:
        a, na = summarize(fixed_bits, snr, rng)
        b, nb = summarize(lambda s, r: fixed_errors(K_ERRORS, s, r), snr, rng)
        rows.append([snr, theory(snr), a, na, b, nb])
        print(f"{snr} dB  BER {theory(snr):.2e}  fixed bits {a:.1f}% ({na:.0f})"
              f"  fixed errors {b:.1f}% ({nb:.0f})", flush=True)
    sweep = [[k, *summarize(lambda s, r, k=k: fixed_errors(k, s, r), EBN0_SWEEP, rng)]
             for k in K_SWEEP]
    for k, e, n in sweep:
        print(f"K={k}: {e:.1f}% ({n:.0f} bits)")

    with open(OUT / "results.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["experiment", "ebn0_db", "ber_theory", "rule", "target",
                      "relative_rms_error_percent", "mean_bits"])
        for snr, p, a, na, b, nb in rows:
            out.writerow(["rules", snr, f"{p:.4e}", "fixed_bits", N_BITS, f"{a:.2f}", f"{na:.0f}"])
            out.writerow(["rules", snr, f"{p:.4e}", "fixed_errors", K_ERRORS, f"{b:.2f}", f"{nb:.0f}"])
        for k, e, n in sweep:
            out.writerow(["sweep", EBN0_SWEEP, f"{theory(EBN0_SWEEP):.4e}", "fixed_errors", k,
                          f"{e:.2f}", f"{n:.0f}"])

    r = np.array(rows, dtype=float)
    fig, ax = plt.subplots(figsize=(3.45, 2.05))
    ax.plot(r[:, 0], r[:, 2], "o-", color="#A8442A", lw=1.4, ms=5, label="Fixed bits ($10^5$ bits)")
    ax.plot(r[:, 0], r[:, 4], "s--", color="#2F5D8C", lw=1.4, ms=5, label="Fixed errors (100 errors)")
    ax.set_ylim(0, 25)
    ax.set_xticks(EBN0_DB)
    style(ax, "$E_b/N_0$ (dB)", "Relative RMS error (%)")
    fig.savefig(OUT / "error-by-snr.pdf", bbox_inches="tight", metadata={"CreationDate": None})

    s = np.array(sweep, dtype=float)
    fig, ax = plt.subplots(figsize=(3.45, 2.05))
    grid = np.geomspace(8, 400, 50)
    ax.loglog(grid, 100 / np.sqrt(grid), "-", color="#777777", lw=1.2, label=r"Rule of thumb, $100/\sqrt{K}$")
    ax.loglog(s[:, 0], s[:, 1], "s", color="#2F5D8C", ms=6, label="Simulation")
    ax.set_xticks(K_SWEEP, [str(k) for k in K_SWEEP])
    ax.set_yticks([5, 10, 20, 40], ["5", "10", "20", "40"])
    ax.minorticks_off()
    style(ax, "Number of errors counted, $K$", "Relative RMS error (%)")
    fig.savefig(OUT / "error-by-count.pdf", bbox_inches="tight", metadata={"CreationDate": None})


if __name__ == "__main__":
    main()
