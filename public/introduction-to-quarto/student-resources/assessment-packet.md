# Student assessment packet

All datasets are synthetic. Each chapter set is worth 20 points. Submit source, evidence and interpretation; report any unavailable software rather than inventing output.

## Chapter 1: Reproducibility

1. **Conceptual (4 points).** Distinguish a source document, an input dataset and a rendered artifact.
2. **Technical (8 points).** For waits 10, 12, 15, 18, 25, calculate mean and median. Replace 25 by 35 and repeat.
3. **Applied (8 points).** Prepare a handoff folder for a clinic report; specify three acceptance tests.

## Chapter 2: Installation

1. **Conceptual (4 points).** Explain why a working Python terminal does not guarantee a working Quarto kernel.
2. **Technical (8 points).** Create a virtual environment, install jupyter, and record the output of quarto check and python --version.
3. **Applied (8 points).** Diagnose a report that works on one computer but cannot import pandas on another.

## Chapter 3: Markdown and YAML

1. **Conceptual (4 points).** Distinguish document metadata from body content.
2. **Technical (8 points).** Write YAML for an HTML report with title Clinic Summary and toc enabled; create two level-two headings.
3. **Applied (8 points).** Produce a reader-facing report and an analyst-facing report from a shared source; explain what differs.

## Chapter 4: R reports

1. **Conceptual (4 points).** Explain why missing waits must not be replaced with zero without justification.
2. **Technical (8 points).** In R calculate observed mean, median and strict exceedance of 15 for c(10,12,15,18,25,NA).
3. **Applied (8 points).** Write a clinic report with a generated summary and a missingness statement.

## Chapter 5: Python reports

1. **Conceptual (4 points).** Explain the distinction between a missing value and a zero in pandas.
2. **Technical (8 points).** Read the supplied waits.csv, drop missing waits, calculate mean and median, then compare >15 and >=15.
3. **Applied (8 points).** Create an executable report with an assertion that detects accidental replacement of missing waits by zero.

## Chapter 6: Mathematical publishing

1. **Conceptual (4 points).** Explain why a tangent approximation is local.
2. **Technical (8 points).** For C(t)=80 exp(-0.2t), calculate C(2), C prime(2), and the tangent estimate at t=2.5.
3. **Applied (8 points).** Create a numbered equation and an accessible figure comparing the exact and tangent models.

## Chapter 7: Citations

1. **Conceptual (4 points).** Distinguish a citation key from a bibliographic entry.
2. **Technical (8 points).** Create two fictional BibTeX records with distinct keys and cite them in a sample document; label them as fictional.
3. **Applied (8 points).** Audit a paragraph with three empirical claims against its sources.

## Chapter 8: Research manuscripts

1. **Conceptual (4 points).** Explain why a small p-value is not a measure of clinical importance.
2. **Technical (8 points).** For standard waits 18,22,15,25,20,17,24,19 and new waits 12,16,14,19,11,17,15,13 compute new minus standard and Welch interval.
3. **Applied (8 points).** Write a synthetic IMRaD report and sensitivity analysis omitting the largest new-group wait.

## Chapter 9: Presentations

1. **Conceptual (4 points).** Explain why a presentation should not simply reproduce a manuscript.
2. **Technical (8 points).** Prepare three slides on mean versus median for waits 10,12,15,18,25; include one prediction prompt.
3. **Applied (8 points).** Create Reveal.js and Beamer versions with accessible labels and space for annotations.

## Chapter 10: Websites

1. **Conceptual (4 points).** Distinguish a website landing page from a book chapter.
2. **Technical (8 points).** Create a website with Home, Research and Teaching pages and relative navigation.
3. **Applied (8 points).** Add a catalog for Book 1 and Book 2, with Book 3 marked draft and excluded from public artifacts.

## Chapter 11: Books

1. **Conceptual (4 points).** Explain why chapter numbering should not be hard-coded.
2. **Technical (8 points).** Build a two-chapter book with a labeled equation in chapter one and a reference in chapter two.
3. **Applied (8 points).** Prepare HTML and PDF editions with identical mathematical content and a release checklist.

## Chapter 12: Interactivity

1. **Conceptual (4 points).** Distinguish client-side computation from server-side execution.
2. **Technical (8 points).** For X normal with mean 20 and SD 6, calculate standard errors for n=9,36,100.
3. **Applied (8 points).** Build a slider investigation with a static worksheet and a prediction question.

## Chapter 13: Themes

1. **Conceptual (4 points).** Explain why semantic markup is preferable to styling each theorem manually.
2. **Technical (8 points).** Calculate contrast for black on white and white on white; compare with 4.5:1.
3. **Applied (8 points).** Create a shared theme for Book 1 and Book 2 with a print alternative.

## Chapter 14: Git

1. **Conceptual (4 points).** Distinguish working tree, staging area and committed snapshot.
2. **Technical (8 points).** In a temporary Git repository commit a report with mean 15, correct it to 16, and inspect git diff before and after staging.
3. **Applied (8 points).** Create a reviewed correction release and demonstrate retrieval of the original version.

## Chapter 15: Deployment

1. **Conceptual (4 points).** Explain why a successful local render does not prove a successful deployment.
2. **Technical (8 points).** Resolve figures/a.png and /figures/a.png relative to https://books.example.org/book-1/chapter.html.
3. **Applied (8 points).** Design a preview and rollback procedure for Book 1 and Book 2.

## Chapter 16: Capstones

1. **Conceptual (4 points).** Distinguish technical success from scientific validity.
2. **Technical (8 points).** Choose one of the six capstones and write three measurable acceptance criteria.
3. **Applied (8 points).** Prepare a reproducible handoff and peer review of the chosen project.
