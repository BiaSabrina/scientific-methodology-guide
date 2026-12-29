# Example paper

<sub>[Home](../README.md) / Example</sub>

**How Many Bits Are Enough? Choosing the Length of a Bit Error Rate Simulation.** Two pages that follow every step of this guide.

| File | What it is |
|---|---|
| [Example-Paper.pdf](Example-Paper.pdf) | The paper, to read |
| [Example-Paper-Overleaf.zip](Example-Paper-Overleaf.zip?raw=true) | The LaTeX project, to open in Overleaf and compare the code with the PDF |
| [simulation/simulate_ber.py](simulation/simulate_ber.py) | The code that makes the numbers and the figures |
| [simulation/results.csv](simulation/results.csv) | The results |

## The idea, without the formulas

When you simulate a communication system, you send random bits and count the errors. How many bits should you send? If you always send the same number, the points with few errors are not reliable. If you wait for the same number of **errors**, all points have a similar precision. The paper measures this difference.

You do not need to be from telecommunications. Look at **how** it is written.

## What to look for

| Look at | And notice |
|---|---|
| The abstract | Five steps, each one marked with a comment in `sections/abstract.tex` |
| The introduction | The "However" that opens the gap |
| The method | Enough details to repeat the work: 4000 repetitions, the seed, the software |
| Fig. 1 and the text next to it | The four moves: point, read, explain, connect |
| Table I | Exact values, with the caption above |
| The conclusion | The answer, the limits and the next step |
| The acknowledgment | How to disclose the use of AI |

## Run the simulation

It takes about two minutes and writes the two figures and the table of results.

```bash
pip install numpy scipy matplotlib
python simulate_ber.py
```

> [!NOTE]
> This is a teaching example. The results are real and you can reproduce them, but the idea is well known, and the paper was not peer reviewed. Do not cite it as research.
