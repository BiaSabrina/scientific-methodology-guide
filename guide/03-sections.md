# 3. Write the sections

<sub>[Home](../README.md) / [Guide](README.md) / Step 3 of 6</sub>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/step-3.svg"><img src="../assets/light/step-3.svg" alt="Step 3 of 6" width="100%"></picture>
</p>

**Each section answers one question. When you know the question, you know what to write.**

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/imrad.svg"><img src="../assets/light/imrad.svg" alt="IMRAD: introduction, why. Method, how. Results, what. Discussion, so what" width="100%"></picture>
</p>

This structure is called **IMRAD**: introduction, method, results and discussion. The figure is wide at the ends and narrow in the middle. You start with the world, go to your work, and come back to the world.

In many IEEE papers, results and discussion are in the same section. That is fine. But first you show, then you explain.

**Do not write in the order of the PDF.** Start with the method, because you already know what you did. Finish with the abstract, because it depends on everything else.

Keep the [example paper](../example/Example-Paper.pdf) open while you read this page.

## 3.1 Method

*File: `sections/2-method.tex`*

**Question: could a stranger repeat your work?**

| Write | Example |
|---|---|
| What you studied | BPSK over an AWGN channel |
| What you did, in order | Simulate, count the errors, stop at 100 errors |
| The details | 4000 repetitions, seed 2026, Python with NumPy |
| How you measured success | Relative RMS error |
| What you compared with | A fixed number of 100,000 bits |

| Weak | Better |
|---|---|
| We simulated a wireless channel many times. | We simulated an AWGN channel 4000 times for each value of E<sub>b</sub>/N<sub>0</sub>. |

**Verbs.** What you did goes in the past: "The simulation **was** repeated 4000 times." What is always true, such as a model or an equation, goes in the present: "The received signal **is** given by (1)."

## 3.2 Results

*File: `sections/3-results.tex`*

**Question: what did you find?** Show processed data, with numbers and units, and without adjectives.

| Weak | Better |
|---|---|
| Our incredible rule is much better. | The relative error stayed between 9.9% and 10.4%, while the fixed-bits rule reached 23.3%. |

Do not repeat every number of a table in the text. Choose the one that answers your question.

## 3.3 Discussion

**Question: so what?** For every figure, make four moves.

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/four-moves.svg"><img src="../assets/light/four-moves.svg" alt="Four moves for each figure: point, read, explain, connect" width="100%"></picture>
</p>

| Move | In the example paper |
|---|---|
| **Point** | Fig. 1 compares the precision of the two rules. |
| **Read** | With a fixed number of bits, the error grows from 1.1% to 23.3%. |
| **Explain** | At 8 dB, 100,000 bits contain only about 19 errors. |
| **Connect** | So the points with the lowest BER are the least reliable. |

Not sure why something happened? Be honest: "One possible reason is..." is a good sentence in science.

## 3.4 Conclusion

*File: `sections/4-conclusion.tex`*

**Question: what do we know now that we did not know before?**

1. **Answer** the question from the introduction, with the main number.
2. **Limitations.** Where may the result not be valid?
3. **Future work.** One or two concrete steps.

Do not add new results here. And do not hide the limitations. The reviewer will see them anyway, and it is much better if you say them first.

## 3.5 Introduction

*File: `sections/1-introduction.tex`*

**Question: why should anyone read this?** Go from wide to narrow in three moves.

| Move | What you say | A sentence to start |
|---|---|---|
| 1. The territory | The topic matters, and this is what we know | "The BER is used to compare..." |
| 2. The gap | Something is missing | "**However**, ..." |
| 3. Your paper | What you do about it | "This paper compares..." |

After the three moves, list your contributions and say what is in each section.

| Weak contribution | Better contribution |
|---|---|
| We contribute to 6G. | We compare two stopping rules at five noise levels. |

No suspense, please. It is a paper, not a detective story.

## 3.6 Abstract

*File: `sections/0-abstract.tex`*

**Question: what is the whole story, in one paragraph?** Many people will read only this. One or two sentences for each step are enough.

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/abstract.svg"><img src="../assets/light/abstract.svg" alt="An abstract in five steps: context, gap and objective, method, results, conclusion" width="100%"></picture>
</p>

An abstract is not a movie trailer. **Tell the ending.** Do not write "the results are discussed". Write the number.

Do not put citations, figures or equations in the abstract. Many conferences ask for 150 to 250 words, so check the limit of yours.

## 3.7 Title and keywords

A good title says **what you did** and **for which problem**.

| Weak | Better |
|---|---|
| A Study About Simulations | Choosing the Length of a Bit Error Rate Simulation |

For the keywords, choose three to five terms that a person would type to find your paper.

## 3.8 Sentences that are easy to read

- **One idea per sentence.** If you run out of air when you read it aloud, cut it in two.
- **Go from the known to the new.** Start with something the reader already has.
- **Connect with a reason.** Use "however" for a contrast and "therefore" for a consequence, not as decoration.
- **Use the same word for the same thing.** If it is a "rule" on page 1, it is not a "strategy" on page 2.
- **Prefer the simple word.** "Use" is better than "utilize".

Need a push? Use the [sentence starters](../toolkit/sentence-starters.md).

## You are done when

- [ ] No text between [brackets] is left in the PDF
- [ ] The conclusion answers the question from the introduction
- [ ] The abstract has at least one number
- [ ] Someone from another area understood the introduction

---

[← Learn Overleaf](02-overleaf.md) &nbsp;&nbsp;·&nbsp;&nbsp; [Add figures, tables and equations →](04-figures-tables-equations.md)
