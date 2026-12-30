# 6. Revise, submit and present

<sub>[Home](../README.md) / [Guide](README.md) / Step 6 of 6</sub>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/step-6.svg"><img src="../assets/light/step-6.svg" alt="Step 6 of 6" width="100%"></picture>
</p>

**Look for the problems before the reviewer does.**

## 6.1 Revise in four passes

Do not try to fix everything at the same time. Each time, look for one thing only.

| Pass | Look for |
|---|---|
| 1. Story | Does the conclusion answer the question from the introduction? |
| 2. Evidence | Does every statement have a number, a figure or a citation? |
| 3. Sentences | Read it aloud. Cut what is long and what is repeated. |
| 4. Details | Numbers, units, acronyms, captions, references and names |

Leave the text alone for a day before the first pass. Then ask someone to read it and tell you, in their own words, what the paper found. If the answer is wrong, the text is not clear yet.

## 6.2 Prepare the final file

1. Read the **call for papers** or the **instructions for authors** again: template, pages, language, format.
2. **Single-blind or double-blind?** In single-blind, the reviewers see your name. In double-blind, they do not. Then hide the authors, the acknowledgments and phrases such as "in our previous work [3]".
3. In Overleaf, open the list of errors and leave it clean.
4. Download the PDF and read it **outside** Overleaf.
5. Go through the [final checklist](../toolkit/checklist.md).

All authors must read the final version and agree with it. And send the paper to **one place at a time**.

> [!TIP]
> Submit a first version one or two days before the deadline. Most systems let you replace the file until the end.

## 6.3 What happens next

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/review.svg"><img src="../assets/light/review.svg" alt="Submit, review, decision, publish. After the decision, you may revise and return to the review" width="100%"></picture>
</p>

Other researchers read your paper and ask difficult questions. Is it new? Is the comparison fair? Do the conclusions really come from the results?

**Rejection is part of the job.** It happens to everybody, including your professors. Read the comments, breathe, improve the paper and send it again.

## 6.4 Answer the reviewers

Copy every comment into a new document and answer all of them, one by one.

| Part | Example |
|---|---|
| Thank them, briefly | Thank you for this comment. |
| Answer | The number of repetitions was missing. We used 4000. |
| Show the change | We added this information to Section II-D: "..." |

You may disagree. Do it politely and with evidence: "We understand the concern. However, Table II shows that..."

To mark the changes in the text, use a color. Add `\usepackage{xcolor}` before `\begin{document}` and write:

```latex
\textcolor{red}{This sentence is new.}
```

Remove the color in the final version.

## 6.5 After it is accepted

- Correct what the reviewers asked and prepare the **final version** (*camera-ready*).
- Put back the names and the acknowledgments, if you removed them.
- Follow the instructions about the PDF and the copyright form.
- At a conference, at least one author usually has to register and present.
- Before you put the PDF on your page, check which version the publisher allows.

> [!TIP]
> Your paper can become part of your dissertation. See [how to reuse it](https://github.com/BiaSabrina/inatel-dissertation-guide/blob/main/guide/05-reusing-papers.md).

## 6.6 Present your work

1. **Tell the story:** problem, idea, result, and why it matters.
2. **One idea per slide.** Pictures, not paragraphs.
3. **Do not memorize a text.** If you understand the idea, you can always say it another way.
4. **Rehearse with a clock**, at least three times.
5. **Prepare the hard questions.** Why this method? Why this baseline? What if the data were different?

And if you do not know the answer? Say: "That is a good question. I have not tested that yet."

## You are done when

- [ ] Someone outside the project read the paper
- [ ] The [final checklist](../toolkit/checklist.md) is complete
- [ ] You have the confirmation of the submission
- [ ] You celebrated. Really. Writing a paper is hard.

---

[← Cite and choose where to publish](05-references-and-venue.md) &nbsp;&nbsp;·&nbsp;&nbsp; [Final checklist →](../toolkit/checklist.md)
