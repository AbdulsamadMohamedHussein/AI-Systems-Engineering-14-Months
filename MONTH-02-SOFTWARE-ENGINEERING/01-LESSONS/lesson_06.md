<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 06 — CONTINUOUS INTEGRATION

### GITHUB ACTIONS · CHECKS THAT BLOCK · FAILING FAST

<img src="https://img.shields.io/badge/GITHUB_ACTIONS-CI-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" />
<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-01_VERSION_CONTROL-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_06-16A34A?style=for-the-badge" />

<br>

**RUN THE CHECKS · BLOCK THE MERGE · TRUST THE GREEN**

*A green tick is a claim that something was verified.
Today you make that claim true.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What CI Actually Is
3. The Feedback Loop
4. Anatomy of a Workflow File
5. Triggers
6. Jobs, Runners and Containers
7. Steps: `uses` versus `run`
8. Checkout and Fetch Depth
9. Python Setup and Caching
10. Matrix Builds
11. Environment and Secrets
12. Least-Privilege Permissions
13. Concurrency and Cancellation
14. Artifacts
15. Timeouts and Flaky Tests
16. Required Checks and Branch Protection
17. Failing Fast or Full Matrix
18. Security: `pull_request_target` and Pinning
19. Self-Hosted Runners
20. Run It Locally First
21. Reproducibility
22. Cost and Minutes
23. Debugging a Red Build
24. Status Visibility
25. Anti-Patterns
26. What You Built Today
27. Cheat Sheet
28. Exercises
29. Assessment
30. What Comes Next
31. Revision Notes
32. Completion Checklist

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Read a workflow file and say what will run, where, and in what order.
- Write a pipeline that runs your Day 02 linter and Day 05 pre-flight on every PR.
- Explain what makes a check *blocking* rather than decorative.
- Avoid the three security mistakes that leak repository secrets through CI.
- Debug a red build from the log instead of pressing "re-run".
- Run the same checks locally so CI is confirmation, not discovery.

---

# 2. WHAT CI ACTUALLY IS

Continuous integration is a **contract**: every change is verified the same way, by a
machine, before it reaches `main`.

The machine does not get tired, does not forget, and does not accept "it works on my
machine". That is the entire value — not the YAML, not the badge.

Three properties make it worth having:

1. **Deterministic.** A clean container, a pinned interpreter, a locked dependency set.
2. **Automatic.** Triggered by the change, not by someone remembering.
3. **Blocking.** A red check stops the merge, or the contract is theatre.

Remove any one and you have a status badge rather than a guarantee.

---

# 3. THE FEEDBACK LOOP

```text
push / open PR
      │
      ▼
workflow triggered  ──►  job 1 (python-code)   ──►  green or red
                    └─►  job 2 (commit-hygiene)
      │
      ▼
branch protection: all required checks green  ──►  merge allowed
                                             └─►  merge blocked
```

Two loops matter:

- **The inner loop** — seconds, on your machine: compile, lint, run the affected tests.
- **The outer loop** — minutes, in CI: the full contract, on a clean machine.

Day 06 is about making the outer loop cheap enough that you trust it and fast enough that
you use it.

---

# 4. ANATOMY OF A WORKFLOW FILE

`.github/workflows/ci.yml`:

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request: {}

permissions:
  contents: read

concurrency:
  group: "ci-${{ github.ref }}"
  cancel-in-progress: true

jobs:
  python-code:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - name: Compile every lesson
        run: python -m compileall -q MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE
```

Vocabulary, one line each:

| Term | Meaning |
|---|---|
| workflow | one YAML file, one purpose |
| trigger (`on`) | the event that starts it |
| job | a group of steps on one runner |
| runner | the fresh VM or container the job executes on |
| step | one command or one action |
| action (`uses`) | a reusable, versioned unit published by GitHub or anyone |
| context | `${{ github.* }}`, `${{ secrets.* }}`, `${{ matrix.* }}` |

---

# 5. TRIGGERS

```yaml
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  schedule:
    - cron: "0 3 * * 1"        # Mondays 03:00 UTC
  workflow_dispatch: {}        # a button in the UI
```

Guidance:

- `pull_request` is the one that protects `main` — it runs on the merge result.
- `push` to `main` is a post-merge alarm; keep it, but do not rely on it for protection.
- `schedule` catches rot: dependency drift, expired credentials, upstream API changes.
- `workflow_dispatch` is for manual runs (a deploy, a backfill, a one-off audit).

Ignore noise deliberately:

```yaml
on:
  pull_request:
    paths-ignore: ["docs/**", "**/*.md"]
```

---

# 6. JOBS, RUNNERS AND CONTAINERS

```yaml
jobs:
  python-code:
    runs-on: ubuntu-latest
```

- Jobs run **in parallel by default**; use `needs:` for order.
- Each job gets a **fresh machine** — nothing survives between jobs except artifacts and
  caches.
- `ubuntu-latest` is the cheap default; `windows-latest` and `macos-latest` cost far more
  minutes.
- For exact environments, run inside a container: `container: python:3.12-slim`.

```yaml
  deploy:
    needs: python-code
    runs-on: ubuntu-latest
```

---

# 7. STEPS: `uses` VERSUS `run`

```yaml
steps:
  - uses: actions/checkout@v4          # an action: someone else's code
  - name: Compile                     # a shell command
    run: python -m compileall -q src
```

- `uses` runs an **action** — pinned by version or, better, by commit SHA.
- `run` executes shell commands in the runner.
- `name` is what appears in the UI; name the steps a human will read during an incident.
- `working-directory`, `env`, `if`, `continue-on-error` refine a step.

Rule of thumb: use `run` for your own project commands, `uses` for environment setup.

---

# 8. CHECKOUT AND FETCH DEPTH

```yaml
- uses: actions/checkout@v4
  with:
    fetch-depth: 0        # full history and all tags
```

By default checkout is **shallow**: one commit, no tags. That breaks anything that walks
history — changelog generation, `git describe`, linting every commit in a PR (Day 02's
linter).

| Need | Setting |
|---|---|
| build and test current code | default (shallow) |
| diff against base branch | `fetch-depth: 0` |
| tags for versioning | `fetch-depth: 0` and `fetch-tags: true` |

---

# 9. PYTHON SETUP AND CACHING

```yaml
- uses: actions/setup-python@v5
  with:
    python-version: '3.12'
    cache: pip
```

- `cache: pip` keys the cache on your requirements/lock files; a hit saves most of the
  install time.
- Pin the interpreter: `3.12`, not `3.x`. "Latest" is a moving target that breaks builds
  on a Tuesday.
- Install explicitly: `python -m pip install -r requirements.txt` — never assume packages.

---

# 10. MATRIX BUILDS

```yaml
strategy:
  matrix:
    python-version: ['3.11', '3.12', '3.13']
    os: [ubuntu-latest, windows-latest]
```

This runs six jobs. Use it for:

- the versions you **claim** to support,
- the OSes your users actually run,
- not as a substitute for a test suite that is slow.

Matrix jobs are independent; one failing cell fails the job, and the others keep running
unless you set `fail-fast: true` (the default) — which cancels siblings on first failure.

---

# 11. ENVIRONMENT AND SECRETS

```yaml
env:
  LOG_LEVEL: info

jobs:
  deploy:
    env:
      API_BASE: https://example.com
```

```yaml
- run: ./deploy.sh
  env:
    API_TOKEN: ${{ secrets.API_TOKEN }}
```

Rules:

- Secrets are **write-only** in the UI and masked in logs; never `echo` them.
- Never print a secret to debug a failure — rotate it instead.
- `GITHUB_TOKEN` is generated per run and expires; prefer it over a personal token.
- Fork PRs do not receive secrets. If a workflow needs them for fork PRs, it is designed
  wrong.

---

# 12. LEAST-PRIVILEGE PERMISSIONS

```yaml
permissions:
  contents: read
```

Default tokens are often broader than the job needs. Declare the minimum:

| Job needs | Permission |
|---|---|
| read the code | `contents: read` |
| comment on a PR | `pull-requests: write` |
| publish a release | `contents: write` |
| push an image | `packages: write` |

A compromised action can only do what the token allows. This one block is the cheapest
security control in the file.

---

# 13. CONCURRENCY AND CANCELLATION

```yaml
concurrency:
  group: "ci-${{ github.ref }}"
  cancel-in-progress: true
```

Push three times in a minute and you have three identical runs. This keeps the newest and
cancels the rest — less queue, faster feedback, fewer wasted minutes.

Exception: do **not** cancel deployments. Use a separate group (`deploy-production`) and
let them queue.

---

# 14. ARTIFACTS

```yaml
- uses: actions/upload-artifact@v4
  if: always()
  with:
    name: coverage
    path: htmlcov/
    retention-days: 7
```

Artifacts carry evidence out of the runner: coverage reports, screenshots from a browser
test, logs from a failed run. `if: always()` keeps them available when the job fails —
which is exactly when you need them.

---

# 15. TIMEOUTS AND FLAKY TESTS

```yaml
jobs:
  python-code:
    timeout-minutes: 10
```

- A default timeout is generous; a hung job burns minutes and blocks the queue.
- A flaky test is a bug in the test, not in CI. "Re-run until green" teaches the team to
  ignore red — the most expensive habit a team can acquire.
- Policy that works: quarantine the flaky test with a linked issue, give it a deadline,
  and never merge on a flaky red.

---

# 16. REQUIRED CHECKS AND BRANCH PROTECTION

CI only blocks a merge if the repository says so. In branch protection for `main`:

- require the `python-code` and `commit-hygiene` checks,
- require at least one approving review (Day 05),
- dismiss stale approvals when new commits arrive,
- require branches to be up to date before merging,
- disallow force pushes and direct pushes.

The pipeline and the protection rule are two halves of one control. A green check that
does not block is a suggestion.

---

# 17. FAILING FAST OR FULL MATRIX

| Strategy | When | Effect |
|---|---|---|
| `fail-fast: true` (default) | you want the first error now | cancels siblings |
| `fail-fast: false` | you are fixing compatibility | shows every broken cell |

Also: order steps cheapest-first. Compile, lint and the commit-message check cost seconds;
the full test suite costs minutes. Fail in ten seconds, not five minutes.

---

# 18. SECURITY: `pull_request_target` AND PINNING

Three mistakes that leak secrets:

1. **`pull_request_target` with a checkout of the PR head.** The workflow runs with secrets
   and executes the fork's code. This is the classic exfiltration hole. Use
   `pull_request` unless you truly need the target context.
2. **Unpinned third-party actions.** `uses: someone/action@main` means their next commit
   runs in your repo with your token. Pin by full SHA:
   ```yaml
   - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11  # v4.1.1
   ```
3. **Echoing the environment.** `env` printed wholesale, or `set -x` in a script with a
   token in scope.

Rule: secrets live in `env` for the one step that needs them, and nowhere else.

---

# 19. SELF-HOSTED RUNNERS

Use them when you need hardware, a private network, or GPU access. Do not use them to save
minutes — they are cheaper per minute and far more expensive per incident:

- you own the patching, the disk, and the isolation,
- a fork PR running on your runner is arbitrary code on your network,
- a stale runner image produces "works in CI" failures nobody can reproduce.

For this curriculum, `ubuntu-latest` is correct.

---

# 20. RUN IT LOCALLY FIRST

Every CI step should be reproducible on your machine with one command:

```bash
python -m compileall -q MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE
python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_02.py --self-test
python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_05.py
```

If CI is where you *discover* failures, the loop is too slow and you will start pushing to
find out. If it is where you *confirm* them, CI stays a tool instead of a lottery.

Tools: `pre-commit` for hooks, `make` or `just` for a single entry point, `act` to run
workflows locally in Docker.

---

# 21. REPRODUCIBILITY

A pipeline that passes today and fails tomorrow without a code change is worse than no
pipeline.

- Pin the interpreter (`3.12`), not `latest`.
- Commit lock files (`requirements.txt`, `poetry.lock`, `package-lock.json`).
- Pin action versions.
- Record the OS image if behaviour depends on it.
- Treat dependency updates as commits, not as surprises: Renovate or Dependabot.

---

# 22. COST AND MINUTES

| Repository | Included minutes |
|---|---|
| public | unlimited on standard runners |
| private | monthly allowance, then per-minute billing |

Cheap habits: cache dependencies, cancel superseded runs, avoid macOS runners unless
needed, keep the matrix honest, don't run the full suite on a docs-only change
(`paths-ignore`).

---

# 23. DEBUGGING A RED BUILD

1. **Read the failing step's log**, not the summary. The summary says which step; the log
   says why.
2. **Distinguish environment from code**: locally green + CI red usually means a missing
   dependency, a different Python version, case-sensitive paths, or a file not committed.
3. **Reproduce the environment**: same interpreter version, fresh virtualenv, `pip install`
   from the lock file.
4. **Check what you did not commit**: `.env.example`, fixtures, generated files.
5. **Re-run only if you suspect infrastructure** — and say so explicitly.

The most common cause, by far: a file that works on your machine because it exists and was
never `git add`ed.

---

# 24. STATUS VISIBILITY

```markdown
![CI](https://github.com/OWNER/REPO/actions/workflows/ci.yml/badge.svg)
```

- The badge is a public claim: keep it green or remove it.
- Require checks on `main` so the badge reflects reality.
- A red badge on `main` is an incident with an owner, not a background colour.

---

# 25. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| CI that does not block merges | Red means nothing | require checks |
| 40-minute pipeline | Pushed to skip it | split jobs, cache, parallelise |
| Testing every matrix cell on every commit | Waste, slow feedback | full matrix nightly, one cell per PR |
| `pull_request_target` + fork checkout | Secret exfiltration | use `pull_request` |
| `@main` on third-party actions | Supply-chain risk | pin by SHA |
| Re-running until green | Hides real flakes | quarantine and fix |
| Secrets in `run:` strings | Leaked in logs | `env:` for one step |
| Workflow duplicated per branch | Drift, confusion | one workflow, conditions inside |

---

# 26. WHAT YOU BUILT TODAY

Two artefacts, both in `MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_06.py`.

**1. The workflow this repository now uses** — rendered from a Python data structure, so
it can be validated before it reaches GitHub:

```yaml
name: CI
on:
  push:
    branches: [main]
  pull_request: {}

permissions:
  contents: read

concurrency:
  group: "ci-${{ github.ref }}"
  cancel-in-progress: true

jobs:
  python-code:        # compile · Day 02 linter self-test · Day 05 pre-flight
  commit-hygiene:     # on PRs only: lint every commit in the range
```

```bash
python lesson_06.py --render              # print it
python lesson_06.py --write .github/workflows/ci.yml
```

**2. A local runner** that executes the same gates on a scratch repository and proves the
pipeline can tell a mergeable branch from an unmergeable one:

```text
SIMULATED RUN · presentable branch
  PASS  compile          all lesson files compile
  PASS  commit-messages  1 commit message(s) pass
  PASS  diff-size        diff is 2 lines
  PASS  tests            OK
  → workflow green

SIMULATED RUN · branch that must be blocked
  FAIL  commit-messages  non-conventional: 'update stuff'
  FAIL  diff-size        diff is 609 lines (limit 400)
  FAIL  tests            FAILED (failures=1)
  → workflow red

PASS   presentable branch produced a green run
PASS   messy branch produced a red run
```

That second run is the point of the whole day: a check that cannot fail is a decoration.
Before trusting any gate, feed it a branch that must be rejected.

---

# 27. CHEAT SHEET

```bash
# render and validate the workflow
python lesson_06.py --render
python lesson_06.py --write .github/workflows/ci.yml

# run the same gates locally
python -m compileall -q MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE
python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_02.py --self-test
python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_05.py

# inspect a run from the CLI
gh run list --limit 5
gh run view <run-id> --log-failed
gh workflow list
```

Workflow skeleton:

```yaml
name: CI
on:
  push: { branches: [main] }
  pull_request: {}
permissions:
  contents: read
concurrency:
  group: "ci-${{ github.ref }}"
  cancel-in-progress: true
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: '3.12', cache: pip }
      - run: python -m pip install -r requirements.txt
      - run: python -m pytest -q
```

---

# 28. EXERCISES

1. **Read a real workflow.** Open any popular repository's `.github/workflows` and identify
   its triggers, jobs, permissions and cache strategy.
2. **Break your own gate.** Make a commit that fails the Day 02 linter and confirm the
   commit-hygiene job (or the local runner) rejects it.
3. **Shrink the loop.** Time your pipeline. Move the cheapest checks first and add caching.
   Record the before/after in your learning log.
4. **Secret drill.** Add a fake `API_KEY = "sk-..."` line to a scratch branch, run
   `lesson_05.py`, and confirm `P010` blocks it. Then delete the branch.
5. **Protection audit.** In a scratch repository, enable required checks and verify that a
   red run actually blocks the merge button.
6. **Reproducibility.** Delete your virtualenv, reinstall from the lock file, and run the
   three CI commands. If anything differs, that is what CI was hiding.

---

# 29. ASSESSMENT

1. Name the three properties that make CI worth having.
2. What is the difference between `pull_request` and `push` triggers for protection?
3. Why does `actions/checkout` default to a shallow clone, and when must you change it?
4. What does `cache: pip` key on, and why does that matter?
5. When is `fail-fast: false` the right choice?
6. Explain the `pull_request_target` risk in two sentences.
7. Where must required checks be declared for a red build to stop a merge?
8. Which gate in today's pipeline would catch a leaked API key?

---

# 30. WHAT COMES NEXT

Day 07 — **Clean code: naming, functions, and the small things reviewers stop mentioning.**
Week 1 ends with the workflow in place and the history readable; Week 2 starts on the code
inside the commits.

The pipeline you built today becomes the guardrail for everything else in Month 2: every
later lesson runs through `python-code`, and every later PR runs through `commit-hygiene`.

---

# 31. REVISION NOTES

## The Rules in Eight Lines

```text
one workflow, one purpose
pin everything: interpreter, actions, dependencies
permissions: the minimum the job needs
cache what is slow, cancel what is superseded
cheapest checks first
a check that does not block is decoration
test your gate with a branch that must fail
run it locally before you run it in the cloud
```

## The Two Questions Before Adding a Check

1. What specific failure does this catch that we have actually seen?
2. What happens the day it goes red — who fixes it, in what amount of time?

---

# 32. COMPLETION CHECKLIST

- [ ] I can read a workflow and say what runs, where, and in what order.
- [ ] I know the difference between `uses` and `run`, and when each applies.
- [ ] I can explain why shallow checkout breaks history-walking jobs.
- [ ] I can add caching and cancel superseded runs.
- [ ] I can write `permissions: contents: read` and say why.
- [ ] I can name the three secret-leaking CI mistakes.
- [ ] I require checks on `main` so a red build blocks the merge.
- [ ] I ran all three CI commands locally and they exit 0.
- [ ] `python lesson_06.py` exits 0 and demonstrates a green and a red run.
- [ ] The repository now runs `.github/workflows/ci.yml` on push and pull request.

---

<div align="center">

# RUN THE CHECKS. BLOCK THE MERGE. TRUST THE GREEN.

### Day 06 — Continuous Integration

*A green tick is a claim.
The gate that can turn red is what makes the claim credible.*

</div>
