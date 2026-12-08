# An Empirical Study of AI-Generated Pull Requests in TypeScript

Code and data for our CMPT 479 paper (in `Paper/CMPT_479__An_empirical_study_of_AI_generated_pull_requests_in_Typescript (6).pdf`). We hand-label 300 human review comments on TypeScript PRs written by five AI agents (Claude Code, Copilot, Cursor, Devin, Codex) from the [AIDev dataset](https://huggingface.co/datasets/hao-li/AIDev).

**AIDev** is a public dataset of 932,791 pull requests opened by AI coding agents across 116,211 GitHub repositories. It has tables for PRs, repositories, reviews and review comments. We use the subsets limited to repositories with more than 100 stars.

- **RQ1:** What mistakes do human reviewers point out most often?
- **RQ2:** Do different AI tools make different kinds of mistakes?
- **RQ3:** Is the mistake type related to the size of the PR?

## Contents

| Path | What it is |
|---|---|
| `scripts/filter.py` | Downloads AIDev and keeps human review comments on TypeScript PRs -> `data/filtered_comments.csv`, `results/funnel.csv` |
| `scripts/sampling.py` | Samples 60 comments per agent for labelling -> `data/sample.csv` |
| `data/labelled_pull_requests.csv` | The 300 sampled comments with our hand labels (`mistake_type`, `researcher's note`, `confidence`) |
| `scripts/fig1.py` | RQ1: mistake type frequency -> `figures/fig1.pdf` |
| `scripts/fig2.py` | RQ2: chi-square test and mistake group by agent -> `figures/fig2.pdf` |
| `scripts/fig3.py` | RQ3: Kruskal–Wallis test and PR size by mistake group -> `figures/fig3.pdf` |
| `scripts/inspect_dataset.py`, `notebooks/` | Quick summary of the AIDev tables |

## Mistake types

Each comment's `mistake_type` is one of the labels below, grouped as in Table I of the paper.

| Group | Mistake type (`mistake_type` value) |
|---|---|
| Broken code | Functional / Logic Bug, Type / API Misuse, Incomplete Implementation |
| Wrong choices | Incorrect Approach, Unnecessary Changes, Documentation Error |
| Gaps & other | Missing Test / Error Handling, Race condition, Naming mismatch |
| — | No mistake |

## Setup

Requires Python 3.12+.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Reproducing the results

Run from the repository root. The figure scripts read the labelled pull requests (`fig1.py` and `fig2.py` use `data/labelled_pull_requests.csv` and `fig3.py` uses `data/labelled_pull_requests_with_size.csv`). Test statistics print to the terminal and figures are saved to `figures/`.

```bash
.venv/bin/python scripts/fig1.py
.venv/bin/python scripts/fig2.py
.venv/bin/python scripts/fig3.py
```

The labelled data is included, so the steps below are optional. Labelling was done by hand, so rerunning them does not recreate `labelled_pull_requests.csv`.

```bash
.venv/bin/python scripts/filter.py      # needs internet to download AIDev from Hugging Face
.venv/bin/python scripts/sampling.py    # fixed seed (200)
```

## AI disclosure

GitHub Copilot was used to help fix and correct mistakes in the scripts, particularly when merging and joining data frames and to help style the figures. Claude was used to help fix formatting issues in the Overleaf (LaTeX) file.

