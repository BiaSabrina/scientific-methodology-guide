# 5. Cite and choose where to publish

<sub>[Home](../README.md) / [Guide](README.md) / Step 5 of 6</sub>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/step-5.svg"><img src="../assets/light/step-5.svg" alt="Step 5 of 6" width="100%"></picture>
</p>

**References are your witnesses. Choose good ones, and check each of them.**

## 5.1 Where to search

| Source | Good for |
|---|---|
| [Google Scholar](https://scholar.google.com) | A wide search. It finds almost everything, good and bad, so you need to filter. |
| [IEEE Xplore](https://ieeexplore.ieee.org) | Engineering, telecommunications and computing |
| [ScienceDirect](https://www.sciencedirect.com) | Many areas, from the publisher Elsevier |
| [PubMed](https://pubmed.ncbi.nlm.nih.gov) | Health and biology |

Put an exact expression between quotes: `"bit error rate" simulation`. Then use the filter by year.

Found one very good paper? Follow it in two directions: the papers **it cites**, and the papers **that cite it** ("Cited by" on Google Scholar).

**Go to the original.** If paper B says that paper A found something, read paper A before you cite it. Sometimes A never said it.

## 5.2 How to read a paper

1. **Five minutes:** title, abstract, figures and conclusion. Is it about your question?
2. **Thirty minutes:** introduction and results. Write one line in your [gap table](01-plan.md#12-find-the-gap).
3. **Everything:** only the few papers that you will compare with.

## 5.3 Cite with BibTeX

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/citation.svg"><img src="../assets/light/citation.svg" alt="The card in references.bib, the key in the text and the number in the PDF" width="100%"></picture>
</p>

1. On the page of the paper, look for **Cite** or **Export**, and choose **BibTeX**.
2. Copy the card and paste it into `references.bib`.
3. Look at the first line. The word after `{` is the key.
4. In the text, write `~\cite{key}`.
5. Click **Recompile**. The number and the list appear.

```latex
The BER is estimated by simulation~\cite{jeruchim1984}.
Two rules were studied before~\cite{haldane1945,mendo2006}.
```

If you do not cite a card, it does not appear in the list. So you can keep all your references in the file.

**Check every card.** Automatic cards often have mistakes.

| Check | Example |
|---|---|
| The names of the authors are complete | `Mendo, Luis and Hernando, Jos{\'e} M.` |
| Capital letters are protected with braces | `{Monte Carlo}`, `{OFDM}` |
| The type is correct | `@article`, `@inproceedings`, `@book` |
| Volume, number, pages and year are there | `pages = {231--241}` |
| It is the published version, not only the preprint | Search for the title again |

LaTeX formats your references. It does not tell you if they are good. That part is still your job.

## 5.4 When to cite

- **Cite** ideas, numbers, methods, figures and definitions that are not yours.
- **Do not cite** what everyone in the area knows, or your own results in this paper.
- **Write with your own words.** Read, close the paper, and write what you understood. Then cite it. Changing a few words of a sentence is still plagiarism.
- **Your own published text also needs a citation.**

## 5.5 Artificial intelligence

IEEE asks authors to **disclose AI-generated content** (text, figures, images or code) in the acknowledgments. Say which system you used, in which sections, and how. For grammar correction alone, disclosure is recommended. [Read the rule](https://conferences.ieeeauthorcenter.ieee.org/author-ethics/guidelines-and-policies/submission-policies/), and check the rule of your venue.

> [!WARNING]
> AI tools can invent references that look real. Open every reference yourself. If you did not find it, do not cite it. You are responsible for every sentence of your paper.

## 5.6 Conference or journal?

Choose the venue **before** you finish the text, because the number of pages changes everything.

| | Conference | Journal |
|---|---|---|
| Length | Often about six pages | Usually longer |
| Time | Fixed dates | No deadline, but the review can take months |
| Review | Often one round | Often several rounds |
| You also get | A presentation and people to talk to | More space for details |

One is not always better than the other. It depends on your area and on how ready the work is.

## 5.7 Check the venue before you trust it

1. **Topic.** Did it publish papers like yours in the last two years? A famous journal outside your topic is still the wrong journal.
2. **Your references.** Where were the papers that you cite published? That is a very good list to start with.
3. **Indicators.** Search for the journal, or better, its ISSN, on [SCImago](https://www.scimagojr.com).
4. **Warning signs.** Acceptance in a few days, hidden fees, or invitations that do not match your area. Use the [Think. Check. Submit.](https://thinkchecksubmit.org) list.

| Indicator | What it says | What it does not say |
|---|---|---|
| Impact factor | Average number of citations of recent articles | That the review is rigorous, or that each article is good |
| SJR | Citations, with more weight when they come from important journals | The quality of your paper |
| H-index | An H-index of 100 means 100 articles with at least 100 citations each | How the journal is today |
| Quartile (Q1 to Q4) | The position in a list. Q1 is the top 25% | Anything without the category. Ask: "Q1 in what?" |

These values change every year. Learn where to find them, not the number.

**If you study in Brazil.** For many years, Qualis classified the journals (A1, A2, B1...). For 2025 to 2028, [CAPES moved the focus from the journal to the article](https://revistapesquisa.fapesp.br/qualis-periodicos-sera-substituido-por-classificacao-com-foco-nos-artigos). The [2021 to 2024 list](https://sucupira.capes.gov.br/avaliacao-quadrienal/qualis-periodico) is still useful to consult, and some programs still use it in their rules. Confirm with your program and your supervisor.

## You are done when

- [ ] You opened and read every paper that you cite
- [ ] Every card in `references.bib` was checked
- [ ] There is no `[?]` in the PDF
- [ ] You know the page limit, the template and the deadline of your venue

---

[← Add figures, tables and equations](04-figures-tables-equations.md) &nbsp;&nbsp;·&nbsp;&nbsp; [Revise, submit and present →](06-revise-and-submit.md)
