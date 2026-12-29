# 4. Add figures, tables and equations

<sub>[Home](../README.md) / [Guide](README.md) / Step 4 of 6</sub>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/step-4.svg"><img src="../assets/light/step-4.svg" alt="Step 4 of 6" width="100%"></picture>
</p>

**Let LaTeX count for you. You never type the number of a figure.**

All the code on this page is already in the [paper starter](../template/IEEE-Paper-Starter.zip?raw=true). Copy, paste and change.

## 4.1 Insert a figure

1. In Overleaf, open the folder `figures` and click **Upload**.
2. Paste this code where the figure should appear:

```latex
\begin{figure}[t]
  \centering
  \includegraphics[width=\columnwidth]{system-model}
  \caption{System model with one transmitter and one receiver.}
  \label{fig:system-model}
\end{figure}
```

| Line | What it does |
|---|---|
| `[t]` | Prefers the top of the column. LaTeX chooses the final place, and that is normal. |
| `\includegraphics` | Shows the file `system-model`. The extension is not necessary. |
| `\caption` | The text **below** the figure |
| `\label` | The nickname of the figure. It always comes **after** the caption. |

For a figure that uses the two columns, write `figure*` in the first and last lines, and `\textwidth` in place of `\columnwidth`.

**Name files with care.** `system-model.pdf` is good. `image23 new final.png` is a problem for the you of next month. Do not use spaces or accents.

## 4.2 Make a chart people can read

| Check | Why |
|---|---|
| Save charts as **PDF**, and photos as PNG or JPG | A PDF does not lose quality when the reader zooms in |
| Write both axes, with units | "SNR (dB)", not only "SNR" |
| Use letters about the size of the caption | The figure becomes small in the column |
| Use different markers, not only colors | Some people print in black and white or do not see all colors |
| Remove what does not help | No 3D, no background, no unnecessary lines |

If you use Python, this is enough for a good start:

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(3.45, 2.2))   # width of one IEEE column, in inches
ax.plot(x, baseline, "o-", label="Baseline")
ax.plot(x, proposed, "s--", label="Proposed")
ax.set_xlabel("SNR (dB)")
ax.set_ylabel("Relative error (%)")
ax.legend(frameon=False)
fig.savefig("error-by-snr.pdf", bbox_inches="tight")
```

The figures of the example paper were made this way. [See the code](../example/simulation/simulate_ber.py).

> [!IMPORTANT]
> A figure from another paper has an owner. Making your own is almost always better. If you need the original, ask the publisher for permission and cite the source.

## 4.3 Build a table

`&` changes the column. `\\` changes the line. That is almost everything.

```latex
\begin{table}[t]
  \centering
  \caption{Simulation Parameters}
  \label{tab:parameters}
  \begin{tabular}{lc}
    \toprule
    Parameter & Value \\
    \midrule
    Modulation     & BPSK \\
    Number of runs & 4000 \\
    \bottomrule
  \end{tabular}
\end{table}
```

- `{lc}` means two columns: the first aligned to the left (`l`), the second in the center (`c`).
- In IEEE papers, the caption of a table goes **above** it.
- `tabular` alone makes only the grid. The `table` around it gives the caption and the number.

**Figure or table?** Use a figure to show a trend. Use a table when the reader needs the exact values.

## 4.4 Write an equation

Inside the text, use dollar signs: `$x_1$`. For an equation with a number:

```latex
The signal-to-noise ratio is
\begin{equation}
  \gamma = \frac{P_s}{P_n},
  \label{eq:snr}
\end{equation}
where $P_s$ is the signal power and $P_n$ is the noise power.
```

| You want | You write |
|---|---|
| x<sub>1</sub> and x² | `x_1` and `x^2` |
| a fraction | `\frac{a}{b}` |
| a square root | `\sqrt{x}` |
| a sum | `\sum_{i=1}^{N} x_i` |
| Greek letters | `\alpha`, `\gamma`, `\sigma` |
| normal letters inside math | `\mathrm{BER}` |

Explain every symbol the first time it appears. And do not leave an empty line before `\begin{equation}` if the sentence continues.

## 4.5 Point to it in the text

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/crossref.svg"><img src="../assets/light/crossref.svg" alt="When a new figure enters, the number in the text changes by itself" width="100%"></picture>
</p>

Imagine you typed "Fig. 1" ten times, and your supervisor asks for a new figure at the beginning. With `\ref`, you do not change anything.

| You write | The reader sees |
|---|---|
| `Fig.~\ref{fig:system-model}` | Fig. 1 |
| `Table~\ref{tab:parameters}` | Table I |
| `\eqref{eq:snr}` | (1) |
| `Section~\ref{sec:method}` | Section II |

The `~` is a space that keeps the word and the number on the same line. IEEE uses "Fig." even at the beginning of a sentence.

**Start every label with its type:** `fig:`, `tab:`, `eq:` or `sec:`. LaTeX does not need it. You will, when you have 40 labels.

> [!TIP]
> Every figure and table must be mentioned in the text. If you never mention it, you may not need it.

## You are done when

- [ ] Every figure has a caption, units and readable letters
- [ ] Every figure, table and numbered equation is mentioned with `\ref` or `\eqref`
- [ ] Every symbol is explained
- [ ] There is no `??` in the PDF

---

[← Write the sections](03-sections.md) &nbsp;&nbsp;·&nbsp;&nbsp; [Cite and choose where to publish →](05-references-and-venue.md)
