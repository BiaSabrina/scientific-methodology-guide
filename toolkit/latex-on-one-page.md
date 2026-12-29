# LaTeX on one page

<sub>[Home](../README.md) / [Toolkit](README.md) / LaTeX on one page</sub>

| You want | You write |
|---|---|
| A section | `\section{Method}` |
| A subsection | `\subsection{System Model}` |
| Bold, italic | `\textbf{text}`, `\textit{text}` |
| A new paragraph | An empty line |
| A comment | `% only you see this` |
| Quotes | ` ``text'' ` |
| The symbols % & _ # $ | `\% \& \_ \# \$` |
| Math in the text | `$x_1 + y^2$` |
| A list with bullets | `\begin{itemize} \item ... \end{itemize}` |
| A list with numbers | `\begin{enumerate} \item ... \end{enumerate}` |
| An acronym | `\ac{SNR}` |
| A figure number | `Fig.~\ref{fig:name}` |
| A table number | `Table~\ref{tab:name}` |
| An equation number | `\eqref{eq:name}` |
| A section number | `Section~\ref{sec:name}` |
| A citation | `~\cite{key}` |
| Two citations | `~\cite{key1,key2}` |
| A link | `\url{https://example.com}` |

Code to copy: [figure](../guide/04-figures-tables-equations.md#41-insert-a-figure), [table](../guide/04-figures-tables-equations.md#43-build-a-table), [equation](../guide/04-figures-tables-equations.md#44-write-an-equation), [reference](../guide/05-references-and-venue.md#53-cite-with-bibtex).

## A complete document

Do you want to see how little is necessary? In Overleaf, choose **New project**, then **Blank project**. Delete everything in `main.tex`, paste this and click **Recompile**.

```latex
\documentclass[conference]{IEEEtran}
\usepackage{amsmath}

\begin{document}

\title{My First Paper}
\author{\IEEEauthorblockN{Your Name}
\IEEEauthorblockA{Your Institution\\
City, Country}}
\maketitle

\begin{abstract}
One paragraph with the whole story.
\end{abstract}

\section{Introduction}
\label{sec:introduction}
Many papers study this topic. However, one question is open.

\section{Method}
The signal-to-noise ratio is
\begin{equation}
  \gamma = \frac{P_s}{P_n},
  \label{eq:snr}
\end{equation}
where $P_s$ is the signal power and $P_n$ is the noise power.
We use \eqref{eq:snr} to answer the question of
Section~\ref{sec:introduction}.

\end{document}
```

Something went wrong? See the [table of errors](../guide/02-overleaf.md#27-when-something-goes-wrong).
