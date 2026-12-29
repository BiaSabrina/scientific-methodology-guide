# 2. Learn Overleaf

<sub>[Home](../README.md) / [Guide](README.md) / Step 2 of 6</sub>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/step-2.svg"><img src="../assets/light/step-2.svg" alt="Step 2 of 6" width="100%"></picture>
</p>

**Go from zero to a PDF on your screen. You do not need to install anything.**

[Overleaf](https://www.overleaf.com) is a website where you write papers in LaTeX. **LaTeX** is a language in which you say *what* something is ("this is the title"), and it decides *how* it looks. That is why papers look so uniform.

## 2.1 Your first PDF

1. Open [overleaf.com](https://www.overleaf.com) and create a free account.
2. [Download the paper starter](../template/IEEE-Paper-Starter.zip?raw=true). Do not unzip it.
3. In Overleaf, click **New project**, then **Existing project (.zip)**.
4. Choose the file. The project opens.
5. Click **Recompile**. The paper appears on the right.

That is it. You already have a paper with title, sections, a figure, a table, an equation and references. Now you only need to replace the content.

> [!NOTE]
> The names of the buttons may change a little. In older versions, the option is called *Upload project*. The [Overleaf documentation](https://docs.overleaf.com/managing-projects-and-files/uploading-a-project) has the current steps.

## 2.2 The three areas

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/overleaf.svg"><img src="../assets/light/overleaf.svg" alt="Overleaf: write the code, click Recompile, look at the paper" width="100%"></picture>
</p>

Files on the left, code in the middle, paper on the right. The whole job is: **write, recompile, look.**

| File | What it is for |
|---|---|
| `main.tex` | The title, the authors and the order of the sections |
| `sections/` | The text, one file for each section |
| `acronyms.tex` | The list of acronyms |
| `references.bib` | The list of references |
| `figures/` | The images |

**Try it now.** Open `main.tex`, find `\title{...}`, write your own title between the braces and click **Recompile**.

## 2.3 Five rules of LaTeX

**1. A command starts with a backslash.** What it acts on goes between braces.

```latex
\section{Introduction}
\textbf{bold}
\textit{italic}
```

**2. What you open, you close.** Every `{` needs a `}`. Every `\begin` needs an `\end`.

```latex
\begin{itemize}
  \item First contribution
  \item Second contribution
\end{itemize}
```

Use `enumerate` in place of `itemize` to get numbers.

**3. An empty line starts a new paragraph.** One line break alone does nothing.

**4. Text after `%` is invisible.** It is a comment, a note for you. The starter uses comments to explain each part.

**5. Some characters are special.** To print them, put a backslash in front.

| You want | You write |
|---|---|
| 20% | `20\%` |
| R&D | `R\&D` |
| file_name | `file\_name` |
| "quotes" | ` ``quotes'' ` |

## 2.4 Sections

```latex
\section{Method}
\label{sec:method}

\subsection{System Model}
```

Never type the number of a section. LaTeX counts for you, and it counts again when you add a new one.

## 2.5 Acronyms

Define each acronym once, in `acronyms.tex`:

```latex
\acrodef{SNR}{signal-to-noise ratio}
```

In the text, always write `\ac{SNR}`. The first time, the reader sees "signal-to-noise ratio (SNR)". After that, only "SNR". For the plural, write `\acp{SNR}`.

> [!IMPORTANT]
> Use `\ac` only in the running text. In titles, captions and table headers, type the acronym yourself.

## 2.6 Work with other people

Click **Share** to invite someone, and **History** to see and restore older versions. In December 2026, the free plan allows [one collaborator per project and keeps the history of the last 24 hours](https://www.overleaf.com/user/subscription/plans). Check the current limits, and ask whether your university offers a paid plan.

> [!TIP]
> Download the source of your project once a week. It is a free backup. The option is in the menu next to the project name.

## 2.7 When something goes wrong

Do not panic if you see 30 errors. **Fix the first one and recompile.** Many of the others will disappear. Click the icon next to **Recompile** to see the list.

| You see | It usually means | Do this |
|---|---|---|
| `Undefined control sequence` | A command is misspelled, such as `\saction` | Correct the name |
| `Missing $ inserted` | A math symbol or `_` is in normal text | Use `$x_1$` for math, or `\_` in text |
| `Missing } inserted` or `Runaway argument` | A brace was not closed | Look at the lines just above |
| `Environment ... undefined` | The name is wrong or a package is missing | Check the name and `\usepackage` |
| `File ... not found` | The image name is different | Compare the name, including capital letters |
| `??` in the text | The `\ref` does not match any `\label` | Copy the label again and recompile |
| `[?]` in the text | The `\cite` key is not in `references.bib` | Copy the key from the file |
| `Overfull \hbox` | Something is wider than the column | Rewrite the line or make the table smaller |
| Timeout | The project takes too long to compile | Use smaller images. The free plan has a [short limit](https://docs.overleaf.com/getting-started/free-and-premium-plans/plan-limits) |

If you are lost, undo your last change, recompile, and add it again in small pieces.

## 2.8 Another way to start

You can also open the official [IEEE Conference Template](https://www.overleaf.com/latex/templates/ieee-conference-template/grfzhhncsfqn) in Overleaf. The starter of this guide uses the same IEEE class, called `IEEEtran`, with the text organized in small files.

## You are done when

- [ ] Your title and your name are in the PDF
- [ ] You added a section and saw the numbers change
- [ ] You caused an error on purpose and fixed it
- [ ] You know where the text, the images and the references go

---

[← Plan the paper](01-plan.md) &nbsp;&nbsp;·&nbsp;&nbsp; [Write the sections →](03-sections.md)
