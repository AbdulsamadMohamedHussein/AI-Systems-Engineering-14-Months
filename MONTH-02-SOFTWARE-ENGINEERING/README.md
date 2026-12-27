<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-14_MONTH_PROGRAMME-0F172A?style=for-the-badge" />

# MONTH 02 — SOFTWARE ENGINEERING

<img src="https://img.shields.io/badge/MONTH-02-2563EB?style=for-the-badge" />
<img src="https://img.shields.io/badge/DAYS-30-16A34A?style=for-the-badge" />
<img src="https://img.shields.io/badge/WEEKS-05-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/STAGE-1_OF_8-0F172A?style=for-the-badge" />

<br>

<img src="https://img.shields.io/badge/Git-2.45-F05032?style=for-the-badge&logo=git&logoColor=white" />
<img src="https://img.shields.io/badge/GitHub_Actions-CI-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" />
<img src="https://img.shields.io/badge/pytest-Testing-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" />
<img src="https://img.shields.io/badge/Docker-Runtime-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
<img src="https://img.shields.io/badge/SQL-Data-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
<img src="https://img.shields.io/badge/Linux-Tooling-FCC624?style=for-the-badge&logo=linux&logoColor=black" />

### From code that works to code others can trust.

**14-MONTH PROFESSIONAL AI SYSTEMS ENGINEERING PROGRAMME**

VERSION CONTROL · CLEAN CODE · TESTING · DOCUMENTATION · SQL

*Month 01 taught you to build it.
Month 02 proves you can be trusted with it.*

</div>

---

## Purpose

Month 01 taught Python well enough to build a working service.

Month 02 teaches the engineering discipline around it:

- Version control that produces readable history.
- Tests that make refactoring safe.
- Design that survives change.
- Documentation that onboards a stranger.
- Linux and tooling that make work reproducible.
- SQL deep enough to trust the data layer.

Everything here is applied to one real project that grows every week:
the **Study Tracker** service from the Month 01 capstone.

---

## Month at a glance

| Week | Days | Focus | Capstone milestone |
|---|---|---|---|
| 1 | 01–06 | Version control and collaboration | PR-driven repo with CI on every push |
| 2 | 07–12 | Clean code and design | Single file split into a package |
| 3 | 13–18 | Testing strategy | pytest suite with coverage gate |
| 4 | 19–24 | Documentation, Linux, tooling | README, ADRs, Dockerfile, Makefile |
| 5 | 25–30 | SQL depth and release | Migrations and tagged `v1.0.0` |

---

## Curriculum

<div align="center">
<img src="https://img.shields.io/badge/WEEK_01-VERSION_CONTROL_%26_COLLABORATION-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/DAYS-01--06-16A34A?style=for-the-badge" />
</div>

### Week 1 — Version Control and Collaboration

| Day | Lesson | Deliverable |
|---|---|---|
| 01 | The Git mental model: blobs, trees, commits, refs, HEAD, index | A repository built by hand, inspected with plumbing commands |
| 02 | Commit hygiene: atomic commits and conventional messages | Commit linter and a rewritten history |
| 03 | Branching: merge versus rebase, conflict resolution | A feature branch resolved both ways |
| 04 | Undoing safely: `restore`, `revert`, `reset`, `reflog` | Recovery of a lost commit |
| 05 | Pull requests and code review | PR template, review checklist, CODEOWNERS |
| 06 | CI with GitHub Actions | Lint and test matrix, caching, status badge |

<div align="center">
<img src="https://img.shields.io/badge/WEEK_02-CLEAN_CODE_%26_DESIGN-2563EB?style=for-the-badge" />
<img src="https://img.shields.io/badge/DAYS-07--12-16A34A?style=for-the-badge" />
</div>

### Week 2 — Clean Code and Design

| Day | Lesson | Deliverable |
|---|---|---|
| 07 | Naming and readability | Rename pass over real capstone code |
| 08 | Function design: size, cohesion, arguments | Three bloated functions refactored |
| 09 | Error handling at boundaries | Exception taxonomy, fail-fast rules |
| 10 | Refactoring I: code smells, extract, inline, move | Before/after refactor with tests held green |
| 11 | Refactoring II: SOLID applied | Repository, service and strategy revisited |
| 12 | Static analysis: ruff, mypy, pre-commit | Clean run with gates configured |

<div align="center">
<img src="https://img.shields.io/badge/WEEK_03-TESTING_STRATEGY-0A9EDC?style=for-the-badge" />
<img src="https://img.shields.io/badge/DAYS-13--18-16A34A?style=for-the-badge" />
</div>

### Week 3 — Testing Strategy

| Day | Lesson | Deliverable |
|---|---|---|
| 13 | Testing strategy: unit, integration, contract, e2e | A four-level suite with a measured test pyramid |
| 14 | Test design: partitions, boundaries, tables, properties | Four suites run against five planted defects |
| 15 | Test doubles: fakes, mocks, DI, monkeypatch | Mock replaced by a fake repository |
| 16 | Integration and API testing | Isolated test database with rollback |
| 17 | Coverage that means something | Hand-built line and branch coverage, compared with mutation kills |
| 18 | TDD and CI gates | Red-green-refactor session, flaky-test policy |

<div align="center">
<img src="https://img.shields.io/badge/WEEK_04-DOCS_%C2%B7_LINUX_%C2%B7_TOOLING-F59E0B?style=for-the-badge" />
<img src="https://img.shields.io/badge/DAYS-19--24-16A34A?style=for-the-badge" />
</div>

### Week 4 — Documentation, Linux and Tooling

| Day | Lesson | Deliverable |
|---|---|---|
| 19 | READMEs that work (Diátaxis) | Four quadrants, an executed quickstart, link checking |
| 20 | ADRs, OpenAPI, docstrings | Validated ADR set, generated index, spec-versus-routes drift |
| 21 | Linux I: files, permissions, pipes, processes | Mode and umask model, real pipes, kill versus protocol |
| 22 | Linux II: shell scripting, env, cron, SSH | Real deploy script, exit-code contract, atomic lock, cron and ssh linters |
| 23 | Reproducible environments: venv, uv, Docker | Real venv, lock drift check, Dockerfile lint, layer-cache model |
| 24 | Task automation: Makefile and hooks | Parsed make graph, three builds, pre-commit policy |

<div align="center">
<img src="https://img.shields.io/badge/WEEK_05-SQL_DEPTH_%26_RELEASE-003B57?style=for-the-badge" />
<img src="https://img.shields.io/badge/DAYS-25--30-16A34A?style=for-the-badge" />
</div>

### Week 5 — SQL Depth and Release

| Day | Lesson | Deliverable |
|---|---|---|
| 25 | Relational design and normalisation | Wide table's six anomalies measured, normalised schema with enforced constraints |
| 26 | Advanced SQL: CTEs and window functions | Streaks, running totals, rank tie behaviour, calendar gaps |
| 27 | Transactions, isolation and locking | Lost update reproduced and fixed two ways, lock-failure demo |
| 28 | Performance: plans, indexes, N+1 | 279x index, 12.8x N+1 fix, 1551x batch transaction, 4.91x index cost |
| 29 | Migrations | Runner with checksums, batched backfill, SQLite rebuild |
| 30 | Release v1.0.0 and final assessment | Release audit, changelog from history, tagged `v1.0.0` |

---

## Repository layout

```text
MONTH-02-SOFTWARE-ENGINEERING/
├── README.md                  This file
├── 01-LESSONS/                lesson_01.md ... lesson_30.md
├── 02-PYTHON-CODE/            lesson_01.py ... lesson_30.py
├── 03-CAPSTONE/               The evolving Study Tracker project
│   ├── study_tracker/         api, service, repository, cli, config
│   ├── tests/                 pytest suite
│   └── docs/adr/              Architecture decision records
├── 04-ASSESSMENTS/            Weekly checks and the final assessment
└── 05-REFERENCE/              Git, SQL and review cheat sheets
```

---

## Tooling

| Tool | Purpose |
|---|---|
| `pytest`, `pytest-cov` | Test runner and coverage |
| `ruff` | Linting and formatting |
| `mypy` | Static type checking |
| `pre-commit` | Git hook automation |
| `uv` (or `venv`) | Dependency and environment management |
| `Docker` | Reproducible runtime |
| `make` | Task runner |
| `hypothesis` | Property-based testing (introduction) |

---

## Definition of done, per day

1. `lesson_NN.md` written in the standard lesson format.
2. Runnable `lesson_NN.py` or `test_*.py`, executed with exit code 0.
3. Files committed and pushed.
4. Completion checklist in the lesson ticked.
5. One sentence added to the daily learning log.

---

## Prerequisites

- Month 01 complete, including the capstone.
- Git 2.28 or newer (`git --version`).
- Python 3.10 or newer.
- A GitHub account with this repository cloned locally.

---

<div align="center">
<img src="https://img.shields.io/badge/PROGRESS-DAY_30_OF_30-16A34A?style=for-the-badge" />
<img src="https://img.shields.io/badge/RELEASE-v1.0.0-0F172A?style=for-the-badge" />
</div>

## Progress

| Week | Status |
|---|---|
| 1 — Version control | Complete |
| 2 — Clean code | Complete |
| 3 — Testing | Complete |
| 4 — Docs, Linux, tooling | Complete |
| 5 — SQL and release | Complete |

---

<div align="center">

*Month 01 proved you can build it.
Month 02 proves you can be trusted with it.*

</div>
